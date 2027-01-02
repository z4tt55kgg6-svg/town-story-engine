"""Story voice: a lively narrator plus a voice for every character (free, Kokoro, runs on this computer).

Used by  python make_video.py voice <name>  when the beats in plan.json have "say" lines:
    "say": [["jax", 2, 9]]      = words 2..9 of this beat are said by jax
    "say": [["leo", 2, 5]]      = Leo tells the story, so he keeps the narrator's voice (just more lively)
Every sentence is made on its own with its own mood (loud, quiet, punch line), so nothing sounds flat, and every
word is timed inside its own piece. Writes audio/vo_raw.wav, audio/vo.wav and timings.json (with "who" per word).
"""
import json
import os
import re
import subprocess
import sys

import numpy as np
import soundfile as sf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "audio_tools")]
import narrate as N  # noqa: E402
import settings  # noqa: E402

SR = N.SR
# who: (voice, pitch up in semitones, speed). "+" mixes two voices half and half.
CAST = {
    "mia": ("af_heart", 1.0, 1.0), "jax": ("am_puck", 1.0, 0.98), "kai": ("am_echo", 2.0, 1.05),
    "skye": ("af_sky", 1.5, 1.0), "zoe": ("af_nova", 1.5, 1.05), "tess": ("af_jessica", 1.0, 1.05),
    "nora": ("af_sarah", 1.0, 1.0), "lily": ("af_bella", 3.5, 1.0), "remy": ("am_liam", 1.5, 1.05),
    "milo": ("am_puck", 4.5, 1.05), "dex": ("am_eric", 1.5, 1.05), "mom": ("af_kore", 0.0, 1.0),
    "dad": ("am_michael", 0.0, 1.0), "grandma": ("bf_emma", 1.0, 0.86), "grandpa": ("bm_george", 0.0, 0.85),
    "prin": ("bm_lewis", 0.0, 0.95), "teacher": ("bm_george", 0.5, 0.98), "teacher_f": ("bf_isabella", 0.5, 0.95),
    "doc": ("am_onyx", 1.0, 0.97), "mayor": ("bm_fable", 0.0, 0.95), "lunch": ("bf_alice", 0.0, 0.92),
    "max": ("af_bella", 6.0, 0.9),                      # Leo's baby brother
    "boss": ("am_michael", 0.0, 1.0), "uncle": ("am_santa", 0.0, 0.95), "holly": ("af_sarah", 0.0, 1.0),
    "phone": ("af_river", 2.0, 1.0), "sign": ("bf_lily", 1.0, 1.0), "crowd": ("af_jessica", 0.0, 0.9),
    "mia_old": ("bf_emma", 2.0, 0.85), "dex_old": ("bm_george", -1.0, 0.8), "leo_old": (None, -1.2, 0.86),
    "tue": (None, -0.8, 0.98), "wed": (None, 1.3, 1.05), "thu": (None, -1.8, 0.9), "sat": (None, 0.6, 1.02),  # Leo from other days
}
SAME = {"maxt": "max", "maxp": "max", "kai2": "kai", "nora2": "nora", "skye2": "skye", "king": "jax", "miao": "mia_old", "dexo": "dex_old", "leo80": "leo_old", "leo45": "leo", "leo60": "leo_old"}


def styles(tts):
    """The narrator keeps the sound of the chosen voice; only its melody (the second half of a Kokoro style) is
    borrowed from a livelier voice."""
    c = settings.load()["voice"]
    base = tts.get_voice_style(c.get("kokoro_voice", "am_adam"))
    lively = float(c.get("lively", 0.65))
    v = base.copy()
    mel = tts.get_voice_style("am_liam")[..., 128:]          # measured: most ups and downs, same pitch as Adam
    v[..., 128:] = (1 - lively) * base[..., 128:] + lively * mel
    return v


def mood(text, who, k, n):
    """(speed, extra pitch, gain dB, pause before) for one sentence."""
    w = len(text.split())
    low = text.lower()
    sp, pi, db, pre = 1.0, 0.0, 0.0, 0.0
    if "!" in text:
        sp, pi, db = 1.04, 0.7, 2.0
    elif "?" in text:
        pi = 0.4
    if re.search(r"\b(quiet|quietly|silence|silent|whisper\w*|slowly)\b", low):
        sp, pi, db = 0.92, -0.5, -2.0
    elif w <= 3 and "!" not in text:                 # punch line: a breath first, then said slowly
        sp, pre = 0.94, 0.12
    if who:                                          # a line that somebody says
        pi, db = pi * 1.3 + (0.6 if who == "leo" else 0.0), db + 1.0
    return sp, pi, db, pre


def pitch(a, st, tempo):
    k = 2 ** (st / 12.0)
    if abs(st) < 0.01 and abs(tempo - 1) < 0.005:
        return a
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af",
                        "asetrate=%d,aresample=%d,atempo=%.5f" % (round(SR * k), SR, tempo / k), "-f", "f32le", "-"],
                       input=a.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).copy()


def roomy(T, toks, dur):
    """No word may last nearly nothing: a squashed word shares the time of its neighbours, by its size."""
    n = len(T)
    if n:
        T[0][0], T[-1][1] = 0.0, dur
    for i in range(1, n):
        T[i - 1][1] = min(T[i - 1][1], T[i][0]) if T[i][0] > T[i - 1][0] else T[i - 1][1]
    for i in range(n):
        need = min(0.09, 0.8 * dur / n)
        a = b = i
        while T[i][1] - T[i][0] < need:
            if a > 0 and (b - i >= i - a or b == n - 1):
                a -= 1
            elif b < n - 1:
                b += 1
            else:
                break
            ws = [N.weight(t) for t in toks[a:b + 1]]
            if T[b][1] - T[a][0] >= need * (b - a + 1) + 0.03:
                s0, t = T[a][0], T[a][0]
                span = T[b][1] - s0
                for k in range(a, b + 1):
                    T[k] = [t, t + span * ws[k - a] / sum(ws)]
                    t = T[k][1]
    return T


def pieces(beats):
    """[(who or None, [word indices])]: one sentence, or one spoken line, each."""
    toks, who = [], []
    for b in beats:
        t = b["text"].split()
        w = [None] * len(t)
        for q in b.get("say", []):
            for k in range(q[1], q[2] + 1):
                w[k] = q[3] if len(q) > 3 else q[0]
        toks += t
        who += w
    out, cur = [], []
    for i, t in enumerate(toks):
        if cur and who[cur[-1]] != who[i]:
            out.append((who[cur[-1]], cur)); cur = []
        cur.append(i)
        if re.search(r"[.!?][\"”')]*$", t):
            out.append((who[i], cur)); cur = []
    if cur:
        out.append((who[cur[-1]], cur))
    fast = []                                        # "Huss. Huss. Huss." is one quick "husshusshuss", no gaps
    for w, idx in out:
        if fast and w == fast[-1][0] and huss(toks, idx) and huss(toks, fast[-1][1]):
            fast[-1] = (w, fast[-1][1] + idx)
        else:
            fast.append((w, idx))
    return toks, who, fast


def huss(toks, idx):
    return all(re.sub(r"\W", "", toks[i]).lower() == "huss" for i in idx)


def make(clip, only=None):
    from kokoro_onnx import Kokoro
    import make_voice as MV
    MV.kokoro_download()
    cfg = settings.load()["voice"]
    tts = Kokoro(*[os.path.join(MV.KOKORO_DIR, f) for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin")])
    nar = styles(tts)
    p0, t0 = float(cfg.get("kokoro_pitch", 0)), float(cfg.get("kokoro_tempo", 1))
    plan = json.load(open(os.path.join(clip, "plan.json"), encoding="utf8"))
    toks, who, segs = pieces(plan["beats"][:only])
    align = N.aligner()
    miss, made = 0, []
    pace = float(cfg.get("lively_pace", 1.36))       # one sentence at a time comes out slower than a whole page
    for si, (w, idx) in enumerate(segs):
        text = re.sub(r"[\"“”]", "", " ".join(toks[i] for i in idx)).strip()
        sp, pi, db, pre = mood(text, w, si, len(segs))
        run = len(idx) > 1 and huss(toks, idx)
        if run:
            text = "-".join(["huss"] * len(idx)) + ("!" if "!" in text else "")
            sp, pre = 1.04, 0.0
        c = CAST.get(SAME.get(w, w)) if w else None
        if c is None or c[0] is None:                # the narrator, or Leo speaking (also when he is old)
            style, st, tempo = nar, p0 - 1.3 + pi + (c[1] if c else 0), t0 * (c[2] if c else 1.0)
        else:
            style, st, tempo = tts.get_voice_style(c[0]), c[1] + pi, c[2]
        a, sr = tts.create(text, voice=style, speed=sp * pace, lang="en-us")
        a = N.tidy(np.asarray(a, np.float32), SR, 0.2)
        # timed before the pitch change (the listener knows normal voices), with a little quiet around the sentence
        z = np.random.default_rng(1).standard_normal(SR // 4).astype(np.float32) * 1e-4
        T = align(np.concatenate([z, a * (0.1 / max(1e-4, float(np.sqrt(np.mean(a * a))))), z]), [toks[i] for i in idx])
        T = [None if x is None else [min(len(a) / SR, max(0.0, v - 0.25)) for v in x] for x in T]
        miss += sum(x is None for x in T)
        T = roomy(N.fill(T, [toks[i] for i in idx], len(a) / SR), [toks[i] for i in idx], len(a) / SR)
        if run:
            T = [[len(a) / SR * k / len(idx), len(a) / SR * (k + 1) / len(idx)] for k in range(len(idx))]
        loud = np.abs(a) > 0.02
        a = a * (0.11 * 10 ** (db / 20) / max(1e-4, float(np.sqrt(np.mean(a[loud] ** 2)))))
        pk = float(np.abs(a).max())
        if pk > 0.95:
            a = np.tanh(a / pk * 1.4) / np.tanh(1.4) * 0.95
        end = toks[segs[si - 1][1][-1]] if si else ""
        gap = 0.0 if not si else 0.04 if not re.search(r"[.!?]", end) and w == segs[si - 1][0] else \
            0.07 if not re.search(r"[.!?]", end) else 0.14 + pre
        made.append((idx, a, T, gap, st, tempo))
    speech, gaps = sum(len(a) / SR / tp for _, a, _, _, _, tp in made), sum(m[3] for m in made)
    fit = 1.0 if only else max(0.92, min(1.15, speech / max(1.0, float(plan.get("seconds", 172)) - gaps - 0.4)))
    out, times, pos = [np.zeros(int(0.02 * SR), np.float32)], [None] * len(toks), int(0.02 * SR)
    for idx, a, T, gap, st, tempo in made:
        n0 = len(a)
        a = pitch(a, st, tempo * fit)
        g = np.zeros(int(gap * SR), np.float32)
        out += [g, a]
        pos += len(g)
        k = len(a) / n0
        for i, (s, e) in zip(idx, T):
            times[i] = [round(pos / SR + s * k, 3), round(pos / SR + e * k, 3)]
        pos += len(a)
    v = np.concatenate(out + [np.zeros(int(0.35 * SR), np.float32)])
    A = os.path.join(clip, "audio")
    os.makedirs(A, exist_ok=True)
    sf.write(os.path.join(A, "vo_raw.wav"), v, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(A, "vo_raw.wav"), "-ar", "48000", "-ac", "1",
                    os.path.join(A, "vo.wav")], check=True)
    dur = len(v) / SR
    json.dump(dict(words=toks, times=times, duration=round(dur, 3), who=who), open(os.path.join(clip, "timings.json"), "w"),
              indent=0)
    print("story voice (kokoro %s, lively) + %s" % (cfg.get("kokoro_voice"), sorted({w for w in who if w})))
    print("final %.1fs  words %d  lines said by characters %d  unaligned %d  fit %.3f" % (
        dur, len(toks), sum(1 for w, _ in segs if w), miss, fit))


if __name__ == "__main__":
    make(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)
