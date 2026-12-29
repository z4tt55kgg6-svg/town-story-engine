"""Make a shorter clip out of a finished one, without drawing or recording again.
python3 tools/auto/shorten.py <clip> <new clip> 0-4,7,8,11 [--go]     (beat numbers to keep; without --go it only lists them)
Voice, word times, scenes and plan are cut at the same picture frames. Then story_render --only-post joins them."""
import json, os, shutil, subprocess, sys, wave
import numpy as np
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, R + "/bounce/tools")
import plan_story
src, dst = [R + "/bounce/clips/" + x for x in sys.argv[1:3]]
FPS, S, fo, _ = plan_story.load(src)
plan, tm = json.load(open(src + "/plan.json")), json.load(open(src + "/timings.json"))
B = plan["beats"]
keep = []
for p in (sys.argv[3] if len(sys.argv) > 3 else "0-%d" % (len(B) - 1)).split(","):
    a, _x, z = p.partition("-"); keep += range(int(a), int(z or a) + 1)
counts = [len(b["text"].split()) for b in B]
assert sum(counts) == len(tm["words"]), "plan and voice do not match"
total = 0
for i in keep:
    total += S[i][2] - S[i][1]
    print("%3d %5.1f  %5.1f  %s" % (i, S[i][2] - S[i][1], total, B[i]["text"]))
print("total %.1f s, %d scenes" % (total, len(keep)))
if "--go" not in sys.argv: sys.exit()
os.makedirs(dst + "/segs"); os.makedirs(dst + "/audio"); shutil.copy(src + "/story.py", dst)
w = wave.open(src + "/audio/vo.wav"); sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth(); assert sw == 2
vo = np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, ch)
words, times, who, audio, cum = [], [], [], [], 0
for n, i in enumerate(keep):
    f0, f1 = fo(S[i][1], S[i][2]); k0 = sum(counts[:i]); k1 = k0 + counts[i]; d = (cum - f0) / FPS
    words += tm["words"][k0:k1]; who += (tm.get("who") or [None] * len(tm["words"]))[k0:k1]
    times += [[round(a + d, 4), round(b + d, 4)] for a, b in tm["times"][k0:k1]]
    p = vo[int(f0 * sr / FPS):int(f0 * sr / FPS) + int((f1 - f0) * sr / FPS)].astype(float)
    p = np.pad(p, ((0, int((f1 - f0) * sr / FPS) - len(p)), (0, 0)))
    r = int(.004 * sr); p[:r] *= np.linspace(0, 1, r)[:, None]; p[-r:] *= np.linspace(1, 0, r)[:, None]
    audio.append(p); cum += f1 - f0
    shutil.copytree("%s/segs/%d" % (src, i), "%s/segs/%d" % (dst, n))
o = wave.open(dst + "/audio/vo.wav", "w"); o.setnchannels(ch); o.setsampwidth(2); o.setframerate(sr)
o.writeframes(np.concatenate(audio).astype("<i2").tobytes()); o.close()
json.dump(dict(tm, words=words, times=times, who=who, duration=cum / FPS), open(dst + "/timings.json", "w"))
json.dump(dict(plan, beats=[B[i] for i in keep]), open(dst + "/plan.json", "w"), indent=1, ensure_ascii=False)
open(dst + "/script.txt", "w").write(" ".join(words) + "\n")
subprocess.run([sys.executable, R + "/bounce/tools/story_render.py", dst, "--only-post"], check=True, cwd=R)
