"""Checks every array the renderer will be given before a GPU ticket is spent: sizes, missing frames, NaN. preflight.py [SHOT,..]"""
import sys; sys.path.insert(0,'src/lib')
import numpy as np, shots as SH, os, glob
bad=0; Z={w:np.load(f'work/static_{w}.npz') for w in ('PAPA','NORA')}
def say(*a):
    global bad; bad+=1; print('PROBLEM',*a)
for w,z in Z.items():
    for f,v in (('Q','rest'),('hand_q','hand_v'),('shoe_q','shoe_v'),('neck_q','neck_v'),('coat_f','coat_v'),('pants_f','pants_v'),('trw_f','trw_rest'),('trb_f','trb_rest')):
        if int(z[f].max())>=len(z[v]): say(w,f,'points past',v)
    for a,b in (('col','rest'),('wet','rest'),('hand_col','hand_v'),('hand_wet','hand_v'),('part','coat_v'),('row','coat_v')):
        if len(z[a])!=len(z[b]): say(w,a,len(z[a]),b,len(z[b]))
SZ=lambda z:dict(P=len(z['rest'])-(len(z['ear_v']) if 'ear_v' in z else 0)-(len(z['nose_v']) if 'nose_v' in z else 0),coat=len(z['coat_v']),pants=len(z['pants_v']),neck=len(z['neck_v']),handsL=len(z['hand_v']),handsR=len(z['hand_v']),shoesL=len(z['shoe_v']),shoesR=len(z['shoe_v']),trim_wool=len(z['trw_rest']),trim_button=len(z['trb_rest']),teeth=int(z['teeth_f'].max())+1,tear=int(z['tear_f'].max())+1,brow=len(z['brow_r']),lash=len(z['lash_r']))
names=sys.argv[1].split(',') if len(sys.argv)>1 else [n for n in SH.SHOTS if SH.SHOTS[n]['who']]
for n in names:
    if not SH.SHOTS[n]['who']: continue
    N=SH.nframes(n); have={int(os.path.basename(f)[:4]) for f in glob.glob(f'work/bake/{n}/????.npz')}; miss=[i for i in range(0,N+2) if i not in have]
    if miss: say(n,'missing',len(miss),'of',N+2,miss[:6]); continue
    for i in (0,(N+1)//2,N+1):
        d=np.load(f'work/bake/{n}/{i:04d}.npz')
        for w,z in Z.items():
            k=w[0]+'_'
            if (w[0] in SH.SHOTS[n]['who'])!=(k+'P' in d.files): say(n,i,w,'presence')
            if k+'P' not in d.files: continue
            for a,m in SZ(z).items():
                if k+a not in d.files: say(n,i,k+a,'absent')
                elif len(d[k+a])!=m: say(n,i,k+a,len(d[k+a]),'expected',m)
            for a in d.files:
                if d[a].dtype.kind=='f' and not np.isfinite(d[a]).all(): say(n,i,a,'not finite')
print('preflight',len(names),'shots,',bad,'problems'); sys.exit(bad>0)
