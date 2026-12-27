"""Draws a second mouth for every face, "<face>_m.png": an open mouth for closed-mouth faces, a closed one for
open-mouth faces. The engine swaps the two while a character says a line. Run: python tools/auto/mouth_faces.py"""
import glob
import os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "generated", "faces")
L = lambda n: Image.open(os.path.join(D, n + ".png")).convert("RGBA")
talk = L("talk").crop((400, 684, 624, 813)); talk = talk.resize((round(talk.width * 1.35), round(talk.height * 1.35)))
blank = L("blank").crop((400, 700, 624, 780)); smile = L("happy").crop((380, 690, 644, 800)); blush = L("blushing")
CLEAR = (0, 0, 0, 0)
for p in sorted(glob.glob(os.path.join(D, "*.png"))):
    n = os.path.basename(p)[:-4]
    if n.endswith("_m"):
        continue
    im = L(n)
    if n in ("joy", "love"):
        im.paste(blush.crop((0, 615, 1024, 1024)), (0, 615))
    elif n == "sob":
        cry = L("cry"); cry.paste(CLEAR, (405, 690, 619, 960))
        im.paste(cry.crop((0, 660, 1024, 1024)), (0, 660))
        im.alpha_composite(blank, (400, 700))
    else:
        top = dict(yawn=590, scream=645, grin=660, furious=680, pain=680, sob=680, shock=678, blushing=690, talk=684).get(n, 690)
        x0, x1 = (405, 619) if n in ("cry", "sob") else (418, 640) if n == "teary" else (330, 700)
        im.paste(CLEAR, (x0, top, x1, 960))
        if n in ("grin", "evil"):
            im.alpha_composite(smile, (380, 690))
        elif n in ("yawn", "scream", "sob", "shock", "talk"):
            im.alpha_composite(blank, (400, 700))
        else:
            im.alpha_composite(talk, (512 - talk.width // 2, 690))
    im.save(os.path.join(D, n + "_m.png"))
