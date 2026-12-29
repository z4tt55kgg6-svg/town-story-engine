"""Turn slow "Huss. Huss. Huss." into one quick "husshusshuss" in a finished clip, without drawing again.
python3 tools/auto/quickhuss.py <clip> <new clip>
The new voice piece goes in, and the pictures of just that moment are sped up to match."""
import json, os, shutil, subprocess, sys, wave
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path[:0] = [R + "/bounce/tools", R + "/audio_tools"]
import plan_story, cast_voice as CV
src, dst = [R + "/bounce/clips/" + x for x in sys.argv[1:3]]
FPS, S, fo, _ = plan_story.load(src)
plan, tm = json.load(open(src + "/plan.json")), json.load(open(src + "/timings.json"))
B, words = plan["beats"], tm["words"]
def wav(p):
    w = wave.open(p); assert w.getsampwidth() == 2 and w.getnchannels() == 1
    return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(float), w.getframerate()
vo, sr = wav(src + "/audio/vo.wav"); spf = sr // FPS; assert spf * FPS == sr
os.makedirs(dst + "/segs"); os.makedirs(dst + "/audio"); shutil.copy(src + "/story.py", dst)
json.dump(plan, open(dst + "/plan.json", "w"), indent=1, ensure_ascii=False); shutil.copy(src + "/script.txt", dst)
cuts, k0 = [], 0                                         # (beat, first frame, old frames, new frames, sound, word times)
for i, b in enumerate(B):
    n = len(b["text"].split())
    for w, idx in CV.pieces([b])[2]:
        if len(idx) > 1 and CV.huss(b["text"].split(), idx):
            tmp = dst + "/_tmp"; os.makedirs(tmp, exist_ok=True)
            t = " ".join(b["text"].split()[j] for j in idx); say = [q for q in b.get("say", []) if q[1] <= idx[0] <= q[2]]
            json.dump(dict(beats=[dict(text=t, say=[[q[0], 0, len(idx) - 1] + q[3:] for q in say])]), open(tmp + "/plan.json", "w"))
            CV.make(tmp, only=1)
            a, r2 = wav(tmp + "/audio/vo.wav"); assert r2 == sr
            t2 = json.load(open(tmp + "/timings.json"))["times"]
            g = [k0 + j for j in idx]; f0 = int(tm["times"][g[0]][0] * FPS); f1 = int(np.ceil(tm["times"][g[-1]][1] * FPS))
            a = a[:int((t2[-1][1] + .02) * sr)]; m = int(np.ceil(len(a) / spf)); assert m < f1 - f0
            s0, s1 = S[i][1], S[i][2]; b0, b1 = fo(s0, s1); assert b0 <= f0 and f1 <= b1, (b0, f0, f1, b1)
            cuts.append((i, f0, f1 - f0, m, np.pad(a, (0, m * spf - len(a))), g, t2))
            print("beat %d: %.2f s -> %.2f s" % (i, (f1 - f0) / FPS, m / FPS))
    k0 += n
def T(t):                                                # old time -> new time
    d = 0.0
    for _i, f0, o, m, *_x in cuts:
        if t >= (f0 + o) / FPS: d += (m - o) / FPS
        elif t > f0 / FPS: return f0 / FPS + d + (t - f0 / FPS) * m / o
    return t + d
times, audio, pos = [[round(T(a), 4), round(T(b), 4)] for a, b in tm["times"]], [], 0
r = int(.004 * sr)
for _i, f0, o, m, a, g, t2 in cuts:
    p = vo[pos:f0 * spf].copy(); p[-r:] *= np.linspace(1, 0, r); audio += [p, a]; pos = (f0 + o) * spf
    st = T(f0 / FPS)
    for j, (x, y) in zip(g, t2): times[j] = [round(st + x, 4), round(st + y, 4)]
audio.append(vo[pos:])
o = wave.open(dst + "/audio/vo.wav", "w"); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr)
o.writeframes(np.concatenate(audio).clip(-32768, 32767).astype("<i2").tobytes()); o.close()
json.dump(dict(tm, times=times, duration=round(T(tm["duration"]), 4)), open(dst + "/timings.json", "w"))
shutil.rmtree(dst + "/_tmp")
N = plan_story.load(dst)[1]
for i in range(len(S)):
    a, b = "%s/segs/%d" % (src, i), "%s/segs/%d" % (dst, i); os.makedirs(b + "/frames")
    fr = sorted(x for x in os.listdir(a + "/frames") if x.endswith(".png")); bake = json.load(open(a + "/bake.json"))
    b0 = fo(S[i][1], S[i][2])[0]; pick = list(range(len(fr)))
    for c in cuts:
        if c[0] == i:
            q = c[1] - b0; pick = pick[:q] + [q + int(k * c[2] / c[3]) for k in range(c[3])] + pick[q + c[2]:]
            base = T(S[i][1])
            for e in bake.get("effects", []) + bake.get("events", []): e["t"] = T(S[i][1] + e["t"]) - base
    n0, n1 = fo(N[i][1], N[i][2]); assert n1 - n0 == len(pick), (i, n1 - n0, len(pick))
    for k, x in enumerate(pick): os.link("%s/frames/%s" % (a, fr[x]), "%s/frames/%04d.png" % (b, k + 1))
    bake["frames"] = [bake["frames"][min(x, len(bake["frames"]) - 1)] for x in pick]
    json.dump(bake, open(b + "/bake.json", "w"))
subprocess.run([sys.executable, R + "/bounce/tools/story_render.py", dst, "--only-post"], check=True, cwd=R)
