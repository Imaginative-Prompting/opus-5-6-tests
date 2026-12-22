"""sh.py sheet|video|export NAME...   (NAME may be a prefix; optional k=v: n=12 cols=4 w=480)"""
import sys,os,time,importlib,glob; os.environ.setdefault("NUMBA_NUM_THREADS","4"); os.environ.setdefault("OPENBLAS_NUM_THREADS","1"); os.environ.setdefault("OMP_NUM_THREADS","1"); os.environ.setdefault("VECLIB_MAXIMUM_THREADS","1"); sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','src')); os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import film
def allshots():
    o=[]
    for m in ('shots1','shots2','shots3','shots4'):
        if os.path.exists(f'src/{m}.py'): o+=importlib.import_module(m).SH
    return o
if __name__=='__main__':
    opt=dict(a.split('=') for a in sys.argv[2:] if '=' in a); nm=[a for a in sys.argv[2:] if '=' not in a]; t=time.time()
    SH=allshots()
    if nm and not [x for x in SH if any(x.name.startswith(n) for n in nm)]: sys.exit('Error: no such shot '+' '.join(nm))
    for s in SH:
        if nm and not any(s.name.startswith(n) for n in nm): continue
        if sys.argv[1]=='sheet': film.sheet(s,n=int(opt.get('n',12)),cols=int(opt.get('cols',4)),W=int(opt.get('w',480)),H=int(opt.get('w',480))*9//16,only=[int(x) for x in opt['f'].split(',')] if 'f' in opt else None)
        if sys.argv[1]=='video': film.video(s)
        if sys.argv[1]=='export': film.export(s)
        print(s.name,s.n,'frames',round(time.time()-t,1),'s',flush=True)
