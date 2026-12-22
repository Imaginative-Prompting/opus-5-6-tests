# frames rendered before the new nose (Blender started 18:32:37 or earlier) in shots where the face is seen: throw away so they match the rest
import os,glob,time
t=time.mktime(time.strptime('2026-12-21 18:42:00','%Y-%m-%d %H:%M:%S')); k=0
for n in 's040 s050 s070 s080 s090 s100 s120 s180 s190 s200 s210 s345 s420'.split():
    for p in glob.glob(f'render/final/{n}/f*.exr'):
        if os.path.getmtime(p)<t: os.remove(p); c=p.replace('render/final','render/comp')[:-4]+'.png'; k+=1; os.path.exists(c) and os.remove(c)
print('removed',k)
