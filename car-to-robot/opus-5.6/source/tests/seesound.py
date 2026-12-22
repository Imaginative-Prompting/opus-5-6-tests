"""picture of the soundtrack: spectrogram, loudness, per-stem levels, with the story's beats marked"""
import sys, numpy as np, soundfile as sf; sys.path.insert(0, 'src'); import film
from scipy.signal import stft; from PIL import Image, ImageDraw
x, sr = sf.read('work/sound.wav'); m = x.mean(1); f, t, Z = stft(m, sr, nperseg=4096, noverlap=3072); S = 20*np.log10(np.abs(Z)+1e-7); W, H = 1500, 460; fr = np.geomspace(28, 18000, H); im = np.stack([np.interp(fr, f, S[:, min(S.shape[1]-1, int(i/W*S.shape[1]))]) for i in range(W)], 1)[::-1]; im = np.clip((im+105)/80, 0, 1); rgb = np.stack([im**.8, im**1.6, .35*im+.4*im**3], -1); A = Image.fromarray((rgb*255).astype(np.uint8)); P = Image.new('RGB', (W, H+330), (14, 14, 18)); P.paste(A, (0, 0)); d = ImageDraw.Draw(P); D = len(m)/sr
z = np.load('work/stems.npz'); col = dict(car=(255, 140, 60), mech=(120, 200, 255), grind=(200, 200, 90), hits=(255, 70, 70), music=(150, 255, 150), sub=(200, 120, 255), mix=(255, 255, 255)); y0 = H+10
def lev(a, sr_): k = int(sr_*.05); n = len(a)//k; return 10*np.log10((a[:n*k].astype(float)**2).reshape(n, -1).mean(1)+1e-9)
for i, (k, c) in enumerate(col.items()):
    a = lev(m, sr) if k == 'mix' else lev(z[k].mean(1), sr/4); q = [(j/len(a)*W, y0+300*np.clip(-v/60, 0, 1)) for j, v in enumerate(a)]; d.line(q, fill=c, width=2 if k == 'mix' else 1); d.text((10+90*i, H+315), k, fill=c)
for q, n in ((-3.5, 'pass'), (-2.35, 'spin'), (0, 'T0'), (.6, 'R foot'), (1.25, 'hand'), (1.66, 'L foot'), (2.6, 'eyes'), (4.1, 'wings'), (6.2, 'step'), (7.38, 'step'), (8.4, 'step'), (10.62, 'end')): X = float(film.screen(q))/D*W; d.line([(X, 0), (X, H+310)], fill=(90, 90, 110)); d.text((X+3, 4), n, fill=(255, 255, 255))
P.save('/tmp/refs03/sound.png'); print('peak', np.abs(x).max())
