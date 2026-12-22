"""clean.py [shot ...]: throws away frames (EXR and picture) that are older than their shot's last export, so an old picture can never count as finished"""
import os,sys,glob
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); k=0
for d in sorted(glob.glob('render/final/*')+glob.glob('render/comp/*')):
    n=os.path.basename(d); j=f'data/shots/{n}/shot.json'
    if (len(sys.argv)>1 and n not in sys.argv[1:]) or not os.path.exists(j): continue
    m=os.path.getmtime(j)
    for p in glob.glob(d+'/f*'):
        e=f'render/final/{n}/'+os.path.basename(p)[:5]+'.exr'
        if os.path.getmtime(p)<m or (p.endswith('.png') and os.path.exists(e) and os.path.getmtime(e)<m): os.remove(p); k+=1
print('cleaned',k)
