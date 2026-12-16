# -*- coding: utf-8 -*-
"""Budget screens in the same full phone as Salary (16/12/2026). The only Budget captures are store graphics
(assets/screens/budget/NN.webp, 540x960, phone cut at the bottom): this crops the real app screen out, removes the
graphic's camera dot, adds a status bar on top and fades the cut bottom into the app background, at 540x1200.
    python3 _tools/budget_screens.py      -> assets/screens/budget/full/NN-{270,405,540,720}.webp"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'screens', 'budget')
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 19)
os.makedirs(os.path.join(D, 'full'), exist_ok=True)
for i in range(1, 9):
    t = 336 if i == 7 else 328
    c = Image.open(os.path.join(D, f'{i:02d}.webp')).convert('RGB').crop((90, t, 450, t + 624))
    c = c.resize((540, 936), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    bg = (251, 247, 238)  # the app background (sampling picks up the store graphic decorations on some screens)
    d = ImageDraw.Draw(c); d.rectangle((0, 0, 540, 30), fill=bg); d.ellipse((258, 9, 282, 33), fill=bg)
    d.rectangle((0, 0, 14, 70), fill=bg); d.rectangle((526, 0, 540, 70), fill=bg)  # edges of the store graphic
    W, H, top = 540, 1200, 46
    out = Image.new('RGB', (W, H), bg); out.paste(c, (0, top))
    fade = Image.new('L', (W, H), 0); fd = ImageDraw.Draw(fade); y0 = top + 936 - 80
    for k in range(80):
        fd.line((0, y0 + k, W, y0 + k), fill=int(255 * (k / 79) ** 1.4))
    fd.rectangle((0, top + 936, W, H), fill=255)
    out = Image.composite(Image.new('RGB', (W, H), bg), out, fade)
    d = ImageDraw.Draw(out); ink = (28, 38, 36)
    d.text((28, 12), '10:24', font=F, fill=ink)
    for k in range(4):
        d.rectangle((432 + k * 7, 25 - k * 4, 436 + k * 7, 30), fill=ink)
    d.pieslice((462, 10, 490, 38), 225, 315, fill=ink)
    d.rounded_rectangle((498, 15, 522, 29), 3, outline=ink, width=2); d.rectangle((501, 18, 516, 26), fill=ink); d.rectangle((523, 19, 525, 25), fill=ink)
    d.rounded_rectangle((190, 1176, 350, 1182), 3, fill=(60, 70, 68))
    for w in (270, 405, 540, 720):
        (out if w == 540 else out.resize((w, w * 20 // 9), Image.LANCZOS)).save(os.path.join(D, 'full', f'{i:02d}-{w}.webp'), quality=85)
print('ok 8 screens')
