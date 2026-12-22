"""rolling finisher: grades every rendered frame as soon as its neighbours exist, until the whole film is there.
usage (from the project root): PYTHONPATH=src work/venv/bin/python tests/roll.py exrdir pngdir [procs]
A graded frame is redone when its render or src/comp.py is newer. Only one of these runs per pngdir."""
import sys, os, time, json, glob, multiprocessing as mp
NF = 518; NB = 8                                                        # the flare is smoothed over +-8 frames
def job(a):
    import cv2, comp; cv2.setNumThreads(3); src, dst, f = a; b, m = comp.read(f'{src}/f_{f:04d}.exr')
    im = comp.finish(comp.tidy(b, f), m, f, 0., .75, False, comp.veil_track(dst, f)); t = f'{dst}/.t_{f:04d}.png'; cv2.imwrite(t, im[..., ::-1]); os.replace(t, f'{dst}/f_{f:04d}.png'); return f
def sun(a):
    import comp; src, f = a; v = comp.measure(comp.read(f'{src}/f_{f:04d}.exr')[0], f); return f, (None if v != v else round(v, 4))
def main():
    src, dst = sys.argv[1:3]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 3; os.makedirs(dst, exist_ok=True); lock = f'{dst}/roll.pid'
    if os.path.exists(lock):
        try: os.kill(int(open(lock).read()), 0); print('another finisher is already at work'); return
        except (ProcessLookupError, ValueError): pass
    open(lock, 'w').write(str(os.getpid())); J = f'{dst}/sunvis.json'; mt = lambda p: os.path.getmtime(p) if os.path.exists(p) else 0
    V = {}; seen = {}; t0 = time.time(); done = 0; tries = {}
    with mp.Pool(n, maxtasksperchild=40) as pool:
        while True:
            E = {f: mt(f'{src}/f_{f:04d}.exr') for f in range(NF)}; have = [f for f in E if E[f]]
            new = [f for f in have if seen.get(f) != E[f]]
            if new:
                for f, v in pool.imap_unordered(sun, [(src, f) for f in new], chunksize=2): V[str(f)] = v; seen[f] = E[f]
                json.dump(V, open(J+'.t', 'w')); os.replace(J+'.t', J)
            cm = mt('src/comp.py'); ok = lambda f: all(E[k] for k in range(max(0, f-NB), min(NF, f+NB+1)))
            todo = [f for f in have if ok(f) and mt(f'{dst}/f_{f:04d}.png') < max(cm, *(E[k] for k in range(max(0, f-NB), min(NF, f+NB+1))))]
            left = [f for f in range(NF) if not E[f] or mt(f'{dst}/f_{f:04d}.png') < max(cm, *(E[k] for k in range(max(0, f-NB), min(NF, f+NB+1))))]
            if not left: break
            if todo:
                for f in pool.imap_unordered(job, [(src, dst, f) for f in todo[:n*4]]): done += 1
                print(f'{done} graded, {len(have)} rendered, {round((time.time()-t0)/60, 1)} min', flush=True)
            else: time.sleep(5)
    os.remove(lock); print('all', NF, 'frames graded', flush=True)
if __name__ == '__main__': main()
