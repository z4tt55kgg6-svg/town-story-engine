#!/usr/bin/env python3
"""Free natural voices from Google's Gemini text-to-speech. Standard library only.

  voice.py speak "TEXT" [--file script.txt] [--out x.wav] [--voice Puck] [--style "excited"] [--model M]
  voice.py voices [--search warm] [--gender male] [--accent American]
  voice.py design NAME "1-2 sentences: age, timbre, accent, delivery" [--gender male]
  voice.py delete NAME_OR_ID
  voice.py use VOICE_NAME_OR_ID [--style "..."]
  voice.py page              (makes voices.html from the samples folder)
  voice.py usage

The key is read from key.txt (or GEMINI_API_KEY). It is never printed. Without one, a placeholder is sent, for
computers where a secure proxy puts the real key in.
"""
import argparse, base64, datetime, html, io, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request, wave

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://generativelanguage.googleapis.com/v1beta/"
MODELS = ["gemini-3.8-flash-tts", "gemini-3.8-flash-lite-tts", "gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"]
PER_DAY, MAX_WORDS = 10, 1500


class ApiError(Exception):
    def __init__(self, code, text):
        super().__init__("Google answered %s: %s" % (code, text[:400]))
        self.code, self.text = code, text


def path(n):
    return os.path.join(HERE, n)


def load(n, d):
    try:
        with open(path(n), encoding="utf8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return d


def save(n, d):
    with open(path(n) + ".tmp", "w", encoding="utf8") as f:
        json.dump(d, f, indent=1)
    os.replace(path(n) + ".tmp", path(n))


def key():
    try:
        with open(path("key.txt"), encoding="utf8") as f:
            k = f.read().strip()
    except OSError:
        k = ""
    return k or os.environ.get("GEMINI_API_KEY", "").strip() or "placeholder"


def call(method, where, body=None, timeout=300):
    r = urllib.request.Request(BASE + where, None if body is None else json.dumps(body).encode(), method=method,
                               headers={"x-goog-api-key": key(), "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=timeout) as a:
            t = a.read()
            return json.loads(t) if t.strip() else {}
    except urllib.error.HTTPError as e:
        raise ApiError(e.code, e.read().decode("utf8", "replace")) from None


def today():
    return (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=8)).strftime("%Y-%m-%d")


def used(model, add=0, full=False):
    u = load("usage.json", {})
    u = {today(): u.get(today(), {})}
    n = PER_DAY if full else u[today()].get(model, 0) + add
    u[today()][model] = n
    if add or full:
        save("usage.json", u)
    return n


def wait_time(text):
    """Seconds to wait after a 429, read from Google's answer; None when it does not say."""
    m = re.search(r"retry in ((?:[\d.]+\s*(?:ms|h|m|s)\s*)+)", text, re.I) or re.search(r'retryDelay"?\s*:\s*"([\d.]+s)"', text)
    if not m:
        return None
    return sum(float(a) * {"h": 3600, "m": 60, "s": 1, "ms": .001}[b.lower()]
               for a, b in re.findall(r"([\d.]+)\s*(ms|h|m|s)", m.group(1), re.I))


def audio_in(o):
    """Every base64 audio piece in the answer, in order."""
    if isinstance(o, dict):
        if o.get("type") == "audio" and o.get("data"):
            return [o["data"]]
        return [x for v in o.values() for x in audio_in(v)]
    return [x for v in o for x in audio_in(v)] if isinstance(o, list) else []


def wav(b):
    """(params, frames) of a WAV, or of raw 24 kHz mono sound."""
    if b[:4] != b"RIFF":
        return (1, 2, 24000), b
    with wave.open(io.BytesIO(b)) as w:
        return (w.getnchannels(), w.getsampwidth(), w.getframerate()), w.readframes(w.getnframes())


def write(out, parts):
    fm = wav(parts[0])[0]
    with wave.open(out, "wb") as w:
        w.setnchannels(fm[0]); w.setsampwidth(fm[1]); w.setframerate(fm[2])
        for p in parts:
            f, d = wav(p)
            if f != fm:
                raise SystemExit("The parts came back in different sound formats.")
            w.writeframes(d)
    return sum(len(wav(p)[1]) for p in parts) / fm[0] / fm[1] / fm[2]


def split(text):
    if len(text.split()) <= MAX_WORDS:
        return [text]
    out, cur = [], ""
    for s in re.split(r"(?<=[.!?])\s+", text):
        if cur and len((cur + " " + s).split()) > MAX_WORDS:
            out.append(cur); cur = ""
        cur = (cur + " " + s).strip()
    return out + [cur]


def one(text, voice, style, models):
    part = {"type": "text", "text": text}
    if style:
        part["annotations"] = [{"type": "speech_metadata", "style": style}]
    last = None
    for m in models:
        if used(m) >= PER_DAY:
            continue
        body = {"model": m, "input": [{"type": "user_input", "content": [part]}], "response_format": {"type": "audio"},
                "generation_config": {"speech_config": [{"voice": voice}]}}
        for _ in range(4):
            try:
                a = audio_in(call("POST", "interactions", body))
                used(m, 1)
                if not a:
                    raise SystemExit("Google answered without any sound.")
                return b"".join(base64.b64decode(x) for x in a) if len(a) == 1 else join(a), m
            except ApiError as e:
                last = e
                if e.code == 429:
                    w = wait_time(e.text)
                    if w is not None and w < 60:
                        time.sleep(w + 1)
                        continue
                    used(m, full=True)
                elif e.code in (500, 502, 503, 504):
                    time.sleep(5)
                    continue
                elif e.code != 404:                  # a wrong key, voice or request fails the same everywhere
                    raise SystemExit(str(e))
                break
    raise SystemExit("No free requests left today on any model. They come back at midnight Pacific.%s"
                     % ("\n%s" % last if last else ""))


def join(a):
    b = io.BytesIO()
    write(b, [base64.b64decode(x) for x in a])
    return b.getvalue()


def voice_id(v):
    return load("voices.json", {}).get(v, {}).get("id", v)


def speak(text, out, voice=None, style=None, model=None):
    c = load("config.json", {})
    v = voice_id(voice or c.get("voice", "Kore"))
    style = c.get("style") if style is None else style
    ms = [model] if model else MODELS[:2] if v.startswith("voice_") else MODELS     # own voices need a 3.8 model
    parts, names = [], []
    for t in split(text.strip()):
        b, m = one(t, v, style, ms)
        parts.append(b); names.append(m)
    s = write(out, parts)
    print("%s  %.1f s  voice %s  model %s" % (out, s, voice or c.get("voice", "Kore"), ", ".join(dict.fromkeys(names))))


def voices(a):
    q = {k: v for k, v in dict(search=a.search, gender=a.gender, accent=a.accent, page_size=1000).items() if v}
    while True:
        r = call("GET", "voices?" + urllib.parse.urlencode(q))
        for v in r.get("voices", []):
            print(" | ".join(str(v.get(k) or "") for k in ("id", "display_name", "type", "gender", "accent", "description")))
        if not r.get("next_page_token"):
            return
        q["page_token"] = r["next_page_token"]


def design(name, text, gender):
    d = {"model": MODELS[0], "type": "prompted", "display_name": name, "language_code": "en-US", "prompted": {"input": text}}
    if gender:
        d["gender"] = gender
    r = call("POST", "voices", {"store": True, "voice": d})
    own = load("voices.json", {})
    own[name] = {"id": r["id"], "description": text, "expires": r.get("expire_time")}
    save("voices.json", own)
    os.makedirs(path("samples"), exist_ok=True)
    s = (r.get("sample_audio") or {}).get("data")
    if s:
        fm, fr = wav(base64.b64decode(s))
        write(path("samples/%s.wav" % name), [raw_cut(fm, fr)])
    print("%s  id %s  expires %s  sample %s" % (name, r["id"], r.get("expire_time"), "yes" if s else "no"))


def raw_cut(fm, fr, sec=12):
    b = io.BytesIO()
    with wave.open(b, "wb") as w:
        w.setnchannels(fm[0]); w.setsampwidth(fm[1]); w.setframerate(fm[2])
        w.writeframes(fr[:sec * fm[0] * fm[1] * fm[2]])
    return b.getvalue()


def delete(v):
    call("DELETE", "voices/" + urllib.parse.quote(voice_id(v), safe=""))
    save("voices.json", {n: d for n, d in load("voices.json", {}).items() if v not in (n, d["id"])})
    print("deleted", v)


def page():
    own, about, row = load("voices.json", {}), load("about.json", {}), []
    for f in sorted(os.listdir(path("samples"))):
        if f.endswith(".wav"):
            n = f[:-4]
            with open(path("samples/" + f), "rb") as h:
                b = base64.b64encode(h.read()).decode()
            d = own.get(n, {}).get("description") or about.get(n, "Studio voice")
            row.append('<div><h2>%s</h2><p>%s</p><audio controls src="data:audio/wav;base64,%s"></audio>'
                       '<button data-n="%s">Pick</button></div>' % (html.escape(n), html.escape(d), b, html.escape(n)))
    with open(path("voices.html"), "w", encoding="utf8") as f:
        f.write("""<!DOCTYPE html><meta charset=utf-8><meta name=viewport content="width=device-width"><title>Pick a voice</title>
<style>body{font:18px system-ui;max-width:640px;margin:24px auto;padding:0 16px;background:#14161c;color:#eee}
div{background:#22252e;border-radius:14px;padding:14px 18px;margin:14px 0}h2{margin:0}p{margin:6px 0 10px;color:#bbb}
audio{width:100%}button{font:inherit;margin-top:10px;padding:10px 22px;border:0;border-radius:10px;background:#4c8dff;color:#fff}</style>
<h1>Pick a voice</h1>""" + "\n".join(row) + """<script>document.querySelectorAll("button").forEach(b=>b.onclick=()=>{
navigator.clipboard&&navigator.clipboard.writeText(b.dataset.n).catch(()=>{});b.textContent="Picked: "+b.dataset.n})</script>""")
    print(path("voices.html"), len(row), "voices")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="c", required=True)
    a = s.add_parser("speak"); a.add_argument("text", nargs="?"); a.add_argument("--file"); a.add_argument("--out", default="voice.wav")
    a.add_argument("--voice"); a.add_argument("--style"); a.add_argument("--model")
    a = s.add_parser("voices"); [a.add_argument("--" + k) for k in ("search", "gender", "accent")]
    a = s.add_parser("design"); a.add_argument("name"); a.add_argument("text"); a.add_argument("--gender")
    a = s.add_parser("delete"); a.add_argument("voice")
    a = s.add_parser("use"); a.add_argument("voice"); a.add_argument("--style")
    s.add_parser("page"); s.add_parser("usage")
    a = p.parse_args()
    try:
        if a.c == "speak":
            if a.file:
                with open(a.file, encoding="utf8") as f:
                    a.text = f.read()
            if not (a.text or "").strip():
                p.error("give some text, or --file")
            speak(a.text, a.out, a.voice, a.style, a.model)
        elif a.c == "voices":
            voices(a)
        elif a.c == "design":
            if not re.fullmatch(r"[\w -]+", a.name):
                p.error("use only letters, numbers, spaces and - in the name")
            design(a.name, a.text, a.gender)
        elif a.c == "delete":
            delete(a.voice)
        elif a.c == "use":
            save("config.json", {"voice": a.voice, **({"style": a.style} if a.style else {})}); print("default voice:", a.voice)
        elif a.c == "page":
            page()
        else:
            print("\n".join("%-32s %d of %d" % (m, used(m), PER_DAY) for m in MODELS))
    except ApiError as e:
        raise SystemExit(str(e))


if __name__ == "__main__":
    main()
