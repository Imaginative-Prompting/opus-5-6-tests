"""film.py [--sec S] [--max-min M] [--passes 0,1,...,8] [--shots ..] [--quality final] [--once] : finishes the film unattended.
Renders every missing final frame in passes from coarse to fine, checks each file, retries what failed, and rebuilds out/film.mp4 after every pass.
Pass 1 is a first complete film (post.py carries the shots over the gaps along their motion), the later ones fill it in; see want().
The queue belongs to everyone on this computer: one ticket at a time, five minutes at most (b_shot.py gives up its place by itself), the next one queues only when that has ended.
Safe to stop and start again: finished frames are kept, deleted ones are made again. work/STOP_RUN ends it after the current tickets; work/film_hold.txt lists shots to leave alone for now."""
import sys,os,subprocess,time,glob; sys.path.insert(0,'src/lib'); os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import shots as SH, edl, cv2, numpy as np
A=sys.argv[1:]; arg=lambda k,d:A[A.index(k)+1] if k in A else d
SEC=float(arg('--sec','8')); MAXM=float(arg('--max-min','5')); PASS=[int(x) for x in arg('--passes','0,1,2,3,4,5,6,7,8').split(',')]; Q=arg('--quality','final')
RANK=['S14','S16','S18','S15','S17','S20','S10','S09','S21','S08','S07','S04','S13','S12','S19','S06','S11','S01','S05','S02','S03']
if '--shots' in A: RANK=arg('--shots','').split(',')
def say(*a): 
    s=time.strftime('%H:%M:%S ')+' '.join(map(str,a)); open('work/film.log','a').write(s+'\n'); print(s,flush=True)
def path(n,i): return f'work/frames/{n}/{i:04d}.exr'
# FAST: fast action (first and last frame), every frame has to be real. MED: moving camera or walking. The slow rest is carried over gaps of 4 frames without a visible difference (work/t_gap.py)
FAST=dict(S11=(0,999),S12=(0,999),S13=(0,999),S14=(0,999),S19=(18,56)); MED={'S03','S06','S07','S20','S21'}
def want(n,p):
    """0: one look at every shot; 1: a first complete film, as few frames as carry it; 2: slow shots every 8th, the others every 4th frame; 3,4: the run and the embrace complete; 5: moving shots every 2nd, slow ones every 4th; 6: slow every 2nd; 7: moving shots complete; 8: everything"""
    N=SH.nframes(n); a,b=FAST.get(n,(1,0)); o=[]
    if p==0: return [8*round(N*.55/8)]
    first=4 if n in ('S06','S07','S20') else 8 if n in MED else 16
    for i in range(N):
        last=i==N-1
        if a<=i<=b: q=1 if i%4==0 or last else 3 if i%4==2 else 4
        elif i%first==0 or last: q=1
        elif n in MED: q=2 if i%4==0 else 5 if i%4==2 else 7
        else: q=2 if i%8==0 else 5 if i%8==4 else 6 if i%4==2 else 8
        if q==p: o.append(i)
    return o
def good(f):
    try: a=cv2.imread(f,cv2.IMREAD_UNCHANGED); return a is not None and a.ndim==3 and np.isfinite(a).mean()>.999 and float(a[...,:3].mean())>1e-5
    except Exception: return False
OK={}; FAIL={}; BUSY=set()
def fine(f):
    try: m=os.path.getmtime(f)
    except OSError: OK.pop(f,None); return False
    if OK.get(f)==m: return True
    if good(f): OK[f]=m; return True
    try: os.remove(f)
    except OSError: pass
    return False
def hold():
    try: return set(open('work/film_hold.txt').read().replace(',',' ').split())
    except OSError: return set()
def missing(n,p): return [i for i in want(n,p) if (n,i) not in BUSY and FAIL.get((n,i),0)<4 and not fine(path(n,i))]
class Ticket:
    def __init__(s,jobs,sec):
        s.jobs=jobs; s.all=[(n,i) for n,I in jobs for i in I]; BUSY.update(s.all); a=[]
        for n,I in jobs: a+=(['+'] if a else [])+[n,','.join(map(str,I))+(',' if len(I)==1 else ''),Q,'-k']
        est=max(2,int(round(len(s.all)*sec/60+.5*len(jobs)+.5))); s.t=time.time(); s.log=f'work/tmp/ticket_{int(s.t)}_{len(s.all)}.log'; say('ticket',[(n,len(I)) for n,I in jobs],'est',est,'min')
        s.p=subprocess.Popen(['kit/render','--est',str(est),'--label','film','--','-P','src/b_shot.py','--']+a,stdout=open(s.log,'w'),stderr=subprocess.STDOUT)
    def left(s): return sum(1 for n,i in s.all if not os.path.exists(path(n,i)))
    def close(s):
        d=0
        miss=[]; txt=open(s.log,errors='replace').read()
        for n,i in s.all:
            BUSY.discard((n,i))
            if fine(path(n,i)): d+=1
            else: miss.append((n,i))
        # a frame only counts as failed when Blender itself reported trouble with it; a ticket the computer stopped is simply tried again
        if 'RENDER FAILED' in txt or (d and s.p.returncode==0 and not os.path.exists('work/STOP_RENDER')):
            for m in miss[:1] if 'RENDER FAILED' not in txt else miss: FAIL[m]=FAIL.get(m,0)+1
        L=[l[:200] for l in txt.splitlines() if 'RENDER done' in l or 'FAILED' in l or 'rror' in l or 'started after' in l]; w=[l for l in L if 'started after' in l]
        say('  back',d,'of',len(s.all),'frames in',round((time.time()-s.t)/60,1),'min, exit',s.p.returncode,(w[-1][:60] if w else ''),'| '.join(l for l in L if 'FAILED' in l or 'rror' in l)[:300]); return d
PO=[None]
def post(wait=False):
    """rebuilds the film beside the rendering; one build at a time"""
    if PO[0] is not None and PO[0][0].poll() is None:
        if not wait: return False
        PO[0][0].wait()
    said()
    PO[0]=(subprocess.Popen([sys.executable,'src/post.py','out/film.mp4'],stdout=open('work/tmp/post.log','w'),stderr=subprocess.STDOUT),); say('building the film')
    if wait: PO[0][0].wait(); said()
    return True
def said():
    if PO[0] is not None and PO[0][0].poll() is not None and len(PO[0])==1: say('film:',' | '.join(open('work/tmp/post.log').read().strip().splitlines()[-2:])[:400]); PO[0]=(PO[0][0],1)
def plan(sec):
    """the next batch: the earliest pass that still has frames nobody is working on"""
    H=hold()
    for p in PASS:
        jobs=[]; budget=MAXM*60
        for n in RANK:
            if n in H: continue
            m=missing(n,p)
            if not m: continue
            ov=8 if p==0 else 20; k=int(max(1,(budget-ov)//sec)); jobs.append((n,m[:k])); budget-=ov+sec*len(m[:k])
            if budget<60: break
        if jobs: return jobs
    return None
def passdone(p): return all(fine(path(n,i)) or FAIL.get((n,i),0)>=4 for n in RANK for i in want(n,p))
if __name__=='__main__':
    say('start, passes',PASS,'shots',len(RANK)); T=[]; built=set(); quiet=idle=dirty=0; last=time.time()
    built={p for p in PASS if passdone(p)}
    while True:
        for t in list(T):
            if t.p.poll() is not None:
                T.remove(t)
                if t.close()==0: idle+=1; time.sleep(min(300,20*idle))
                else: idle=0; dirty=max(dirty,1)
        for p in PASS:
            if p not in built and passdone(p): built.add(p); say('pass',p,'complete'); dirty=2 if p else dirty
        said()
        if dirty and time.time()-last>(0 if dirty==2 else 2400 if 1 not in built else 1200) and post(): dirty=0; last=time.time()
        stop=os.path.exists('work/STOP_RUN')
        if stop and not T: say('stopped by file'); sys.exit(0)
        if not stop and not T:
            j=plan(SEC)
            if j: T.append(Ticket(j,SEC))
            else:
                if all(p in built for p in PASS): break
                if hold(): quiet+=1
                elif quiet>5: break
                quiet+=1
        time.sleep(4)
    post(wait=True); say('finished')
