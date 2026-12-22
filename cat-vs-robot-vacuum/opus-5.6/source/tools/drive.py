"""drive.py : renders every missing final frame, one short queue ticket at a time, then composites, cuts, and writes out/film.mp4.
Safe to stop and start again. Order: every other frame of the whole film first (a complete film on twos), then the frames between."""
import os,sys,time,subprocess,json,glob
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0,'src')
Q='final'; SPP=os.environ.get('SPP','48'); import re
ORDER=re.search(r"ORDER='([^']+)'",open('src/edit.py').read()).group(1).split()
def info(n): 
    try: return json.load(open(f'data/shots/{n}/shot.json'))['n'],os.path.getmtime(f'data/shots/{n}/shot.json')
    except Exception: return None
def missing(n,off):
    i=info(n)
    if not i: return []
    o=[]
    for f in range(off,i[0]+1,2):
        p=f'render/{Q}/{n}/f{f:04d}.exr'
        if not (os.path.getmtime(p)>i[1] if os.path.exists(p) else os.path.exists(c:=f'render/comp/{n}/f{f:04d}.png') and os.path.getmtime(c)>i[1]): o.append(f)
    return o
def runs(F):
    """frames -> a-b:2 ranges"""
    o=[]; 
    for f in F:
        if o and f==o[-1][1]+2: o[-1][1]=f
        else: o.append([f,f])
    return o
def hold(): return set(open('data/hold.txt').read().split()) if os.path.exists('data/hold.txt') else set()
def log(*a): print(time.strftime('%H:%M:%S'),*a,flush=True)
if __name__=='__main__':
    fails={}
    while True:
        first=[x for x in (open('data/first.txt').read().split() if os.path.exists('data/first.txt') else []) if x in ORDER]; H=hold(); jobs=[]
        for off in (1,2):
            for n in first+[x for x in ORDER if x not in first]:
                if n in H or fails.get(n,0)>=3: continue
                for a,b in runs(missing(n,off)): jobs.append((n,f'{n}:{a}-{b}:2',(b-a)//2+1))
            if jobs: break
        if not jobs:
            if H: log('waiting on held shots',sorted(H)); time.sleep(30); continue
            log('ALL FRAMES RENDERED'); time.sleep(60)          # stays around: a shot exported again later is picked up
            if os.path.exists('data/stop'): break
            continue
        T=[]; c=0
        for n,j,k in jobs:
            T.append((n,j)); c+=k*8+18
            if c>330: break
        log('ticket',[j for _,j in T],'left',sum(k for _,_,k in jobs)); before=sum(len(missing(n,o)) for n in {n for n,_ in T} for o in (1,2)); p=subprocess.run(['kit/render','--est','6','--label','film','--','-P','src/bl_shot.py','--',Q,'1.0',SPP]+[j for _,j in T],env=dict(os.environ,BUDGET='330'),stdout=open('logs/drive_last.log','w'),stderr=subprocess.STDOUT); after=sum(len(missing(n,o)) for n in {n for n,_ in T} for o in (1,2)); log('exit',p.returncode,'made',before-after)
        if after>=before: fails[T[0][0]]=fails.get(T[0][0],0)+1; log('no progress on',T[0][0]); time.sleep(20)
