import sys
from PIL import Image, ImageDraw, ImageFont
d = sys.argv[1]; span = 4.9
f = ImageFont.truetype('/System/Library/Fonts/Menlo.ttc', 13)
for n in ('side', 'top', 'front', 'rear'):
    im = Image.open(f'{d}/o_{n}.png').convert('RGB'); W, H = im.size; k = W/span; dr = ImageDraw.Draw(im, 'RGBA')
    cy = .55 if n != 'top' else 0
    for i in range(-24, 25):
        u = i*.1; x = W/2+u*k
        if 0 <= x < W:
            dr.line([(x, 0), (x, H)], fill=(255, 255, 255, 90 if i % 5 == 0 else 34))
            lab = {'side': -u, 'top': -u, 'front': u, 'rear': -u}[n]
            dr.text((x+2, 2), f'{lab:.1f}', font=f, fill=(255, 255, 0, 255))
    for i in range(-10, 25):
        v = i*.1; y = H/2-(v-cy)*k
        if 0 <= y < H:
            dr.line([(0, y), (W, y)], fill=(255, 255, 255, 90 if i % 5 == 0 else 34))
            dr.text((2, y+1), f'{(-v if n=="top" else v):.1f}', font=f, fill=(0, 255, 255, 255))
    im.save(f'{d}/g_{n}.png')
