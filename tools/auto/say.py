"""Who says which quoted line. apply(beats, [(start of the beat, who), ...]) adds "say" to the beats, so the character's
own voice reads the words between the quote marks and the mouth moves. who = "leo" keeps the narrator's (Leo's) voice.
A tuple (who on screen, voice) picks another voice, e.g. ("mia", "phone"). Several quotes in a beat: give a list."""
import re


def apply(beats, lines):
    used, open_ = set(), False
    for b in beats:
        t, spans, cur = b["text"].split(), [], None
        for k, w in enumerate(t):
            if re.match(r'^["“(]*["“]', w) or (open_ and cur is None):
                cur, open_ = [k, k], True
            if cur is not None:
                cur[1] = k
                if re.search(r'["”][.,!?]*$', w) and not (cur[0] == k and w.count('"') == 1 and w.startswith('"')):
                    spans.append(cur); cur, open_ = None, False
        if cur is not None:
            spans.append(cur)
        hit = [(s, w) for s, w in lines if b["text"].startswith(s)]
        for s, w in hit:
            used.add(s)
            w = w if isinstance(w, list) else [w]
            assert len(w) == len(spans), (b["text"], w, spans)
            on = b.get("place", {})
            alias = dict(jax=["king"], leo=["leo45", "leo80", "leob"], mia=["miao"])
            fix = lambda p: p if p in on else next((q for q in alias.get(p, []) if q in on), p)  # noqa: E731
            w = [(fix(x[0]), x[1]) if isinstance(x, tuple) else fix(x) if x else x for x in w]
            for x in w:
                if x and (x[0] if isinstance(x, tuple) else x) not in on:
                    print("heard, not seen:", x, "|", b["text"])
            b["say"] = [([x[0]] if isinstance(x, tuple) else [x]) + sp + ([x[1]] if isinstance(x, tuple) else [])
                        for x, sp in zip(w, spans) if x]
        if spans and not hit:
            print("nobody says:", b["text"])
    miss = [s for s, _ in lines if s not in used]
    assert not miss, miss
