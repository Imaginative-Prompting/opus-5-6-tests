import sys, numpy as np; from PIL import Image
ims = []
for f in map(int, sys.argv[1:]):
    z = np.load(f'work/fx/vol_{f:04d}.npz')
    if 'd' not in z.files: print(f, 'empty'); continue
    d = z['d'].astype(np.float32); vx = float(z['vx']); s = np.exp(-d.sum(1)*vx*.95).T[::-1]; t = np.exp(-d.sum(2)*vx*.95).T[::-1]; print(f, d.shape, 'max', d.max(), 'org', z['org'].round(1)); w = 900
    for a in (s, t): im = Image.fromarray(((1-a)*255).astype(np.uint8)); ims.append(im.resize((w, max(8, int(im.size[1]*w/im.size[0])))))
H = sum(i.size[1]+4 for i in ims); S = Image.new('L', (900, H), 60); y = 0
for i in ims: S.paste(i, (0, y)); y += i.size[1]+4
S.save('/tmp/refs03/smoke.png')
