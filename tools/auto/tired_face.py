"""Draws the 'tired' face (droopy half-shut eyes, bags, small frown). Run: python tools/auto/tired_face.py"""
import os
from PIL import Image, ImageDraw
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "generated", "faces")
sus, sad = (Image.open(os.path.join(D, n + ".png")).convert("RGBA") for n in ("sus", "sad"))
im = Image.new("RGBA", sus.size, (0, 0, 0, 0))
im.alpha_composite(sus.crop((0, 440, 1024, 650)), (0, 440))          # half-shut eyes
im.alpha_composite(sad.crop((0, 700, 1024, 860)), (0, 700))          # frown
d = ImageDraw.Draw(im); K = (22, 22, 22, 255)
for x0, y0, x1, y1 in ((205, 385, 440, 325), (585, 325, 820, 385)):  # droopy brows
    d.line((x0, y0, x1, y1), fill=K, width=22)
for cx in (344, 678):                                                # bags
    d.arc((cx - 105, 590, cx + 105, 690), 25, 155, fill=(124, 92, 140, 255), width=16)
im.save(os.path.join(D, "tired.png"))
