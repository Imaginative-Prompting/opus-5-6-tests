"""finish.py : keeps out/film.mp4 fresh while the render runs, and makes the last cut when every frame is in.
Every 25 minutes (or when told by touching data/cutnow) it rebuilds the film from whatever pictures exist; when nothing is missing it makes the final, slower encode, checks it, and stops."""
import os,sys,time,subprocess,json,glob
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0,'tools'); import drive
def log(*a): print(time.strftime('%H:%M:%S'),*a,flush=True)
def state():
    """frames in total, pictures that are finished and up to date"""
    n=0; d=0; g=os.path.getmtime('src/comp.py')
    for s in drive.ORDER:
        i=drive.info(s)
        if not i: continue
        n+=i[0]
        for f in range(1,i[0]+1):
            c=f'render/comp/{s}/f{f:04d}.png'; e=f'render/final/{s}/f{f:04d}.exr'
            if os.path.exists(c) and os.path.getmtime(c)>i[1] and (not os.path.exists(e) or os.path.getmtime(c)>=os.path.getmtime(e)>i[1]): d+=1
    return n,d
def cut(final=False):
    t=time.time(); env=dict(os.environ,PRESET='slow' if final else 'medium',CRF='14' if final else '16'); p=subprocess.run([sys.executable,'tools/cut.py'],env=env,capture_output=True,text=True); log('cut',p.returncode,(p.stdout or p.stderr).strip()[-300:],round(time.time()-t),'s'); return p.returncode==0
def check():
    p=subprocess.run(['ffprobe','-v','error','-count_packets','-show_entries','stream=codec_name,width,height,nb_read_packets,duration','-of','json','out/film.mp4'],capture_output=True,text=True); log('probe',' '.join(p.stdout.split())); return p.returncode==0
if __name__=='__main__':
    last=time.time(); made=-1
    while True:
        n,d=state()
        if d>=n and not os.path.exists('data/keepopen'):
            for i in range(3):
                if cut(True) and check(): break
                time.sleep(30)
            log('FINAL FILM WRITTEN',n,'frames'); break
        if (time.time()-last>1500 or os.path.exists('data/cutnow')) and d!=made:
            if os.path.exists('data/cutnow'): os.remove('data/cutnow')
            log('pictures',d,'of',n); cut(); last=time.time(); made=d
        time.sleep(20)
