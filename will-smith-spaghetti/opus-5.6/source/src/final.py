# Autonomous, resumable render of the film.  Fills every shot coarse to fine through short tickets, one at a time; whatever is missing is always recomputed, so a frame can be
# deleted at any time and comes back with the current code.  When nothing is missing the film is assembled.   final.py  (settings: src/plan.json, re-read before every ticket)
import sys, os, json, time, subprocess, datetime; sys.path.insert(0,'src'); import shots as sh
log=open('work/final.log','a',buffering=1)
def say(*a): print(datetime.datetime.now().strftime('%H:%M:%S'),*a,file=log)
plan=lambda: json.load(open('src/plan.json'))
KIND=lambda n:'dot' if n=='dot' else ('ext' if sh.BY[n].get('ext') else 'int')
def spans(L):
    out=[]
    for i in sorted(L):
        if out and i==out[-1][1]+1: out[-1][1]=i
        else: out.append([i,i])
    return ','.join(f'{a}-{b}' if b>a else f'{a}' for a,b in out)
def have(P,n,i): return os.path.exists(f"{P['out']}/{n}/{i:04d}.png")
def queue(P,bad):
    seen=set(); Q=[]
    for n,L in P.get('first',{}).items():      # frames wanted before anything else (short consecutive runs, to judge motion and flicker)
        for i in L:
            seen.add((n,i))
            if not have(P,n,i) and bad.get((n,i),0)<6: Q.append((0,n,i))
    for st,(slow,fast) in enumerate(P['passes'],1):      # step between frames for quiet shots and for fast ones
        for n in P['order']:
            for i in range(0,sh.BY[n]['n'],fast if n in P['fast'] else slow):
                if (n,i) not in seen:
                    seen.add((n,i))
                    if not have(P,n,i) and bad.get((n,i),0)<6: Q.append((st,n,i))
    return Q
def assemble(P,tag,**kw):
    r=subprocess.run(['python3','src/assemble.py'],capture_output=True,text=True,env=dict(os.environ,**{k:str(v) for k,v in {**P.get('assemble',{}),**kw}.items()})); say('assemble',tag,r.stdout.strip()[-260:],r.stderr.strip()[-300:])
bad={}; n=0; t0=time.time(); bg=None; rounds=0; checked=False
while True:
    P=plan()
    if os.path.exists('work/STOP'): say('stopped by work/STOP'); sys.exit()
    if os.path.exists('work/HOLD'): time.sleep(5); continue
    Q=queue(P,bad)
    if not Q:
        left=[(m['name'],i) for m in sh.SHOTS for i in range(m['n']) if not have(P,m['name'],i)]
        if left and rounds<8: rounds+=1; say('retry round',rounds,'for',len(left),'frames'); bad.clear(); time.sleep(90); continue      # interrupted tickets: wait and try again
        if not checked and not left:
            checked=True; r=subprocess.run(['python3','src/verify.py'],capture_output=True,text=True); odd=[(q.split()[0],int(q.split()[1])) for q in r.stdout.splitlines() if len(q.split())==2 and q.split()[1].isdigit()]; say('check of all frames: to do again',odd[:40],r.stderr[-200:])
            if 0<len(odd)<60:
                for m,i in odd: os.replace(f"{P['out']}/{m}/{i:04d}.png",f'work/old/odd_{m}_{i:04d}.png')
                continue
        break
    st,n0,_=Q[0]; k=KIND(n0); C=[(m,i) for s,m,i in Q if KIND(m)==k and s==st][:P['chunk']]
    if len(C)<P['chunk']: C+=[(m,i) for s,m,i in Q if KIND(m)==k and s!=st][:P['chunk']-len(C)]
    by={}
    for m,i in C: by.setdefault(m,[]).append(i)
    env={**P.get('env',{}),**P.get('env_'+k,{})}; t=time.time(); r=subprocess.run(['src/r.sh',' '.join(f'{m}:{spans(L)}' for m,L in by.items()),f"OUT={P['out']}",f"LABEL={P.get('label','film')}",f"EST={P.get('est',5)}",*[f'{a}={b}' for a,b in env.items()]],capture_output=True,text=True); ok=[c for c in C if have(P,*c)]; n+=1; open('work/tickets.log','a').write(r.stdout)
    say(f'pass {st}',{m:spans(L) for m,L in by.items()},f'{len(ok)}/{len(C)} in {time.time()-t:.0f} s; left {len(queue(P,bad))}')
    if len(ok)<len(C): say(r.stdout[-900:],r.stderr[-300:])
    for c in C:
        if c not in ok: bad[c]=bad.get(c,0)+1
    if not ok: time.sleep(15)
    if P.get('every') and st>=P.get('from',5) and n%P['every']==0 and (bg is None or bg.poll() is not None):      # a complete, moving version in out/ while the render goes on
        bg=subprocess.Popen('python3 src/inbetween.py && python3 src/assemble.py',shell=True,stdout=open('work/progress.log','a'),stderr=subprocess.STDOUT,env=dict(os.environ,**{k:str(v) for k,v in P.get('assemble',{}).items()},PRE='veryfast',CRF='17')); say('progress film started')
if bg is not None: bg.wait()
say('render finished after %.0f min'%((time.time()-t0)/60))
if any(not have(plan(),m['name'],i) for m in sh.SHOTS for i in range(m['n'])): say('some frames missing: filled from their neighbours'); subprocess.run(['python3','src/inbetween.py'],stdout=log,stderr=log,env=dict(os.environ,NP='4'))
assemble(plan(),'final',PRE='slow',CRF=15); say('done')
