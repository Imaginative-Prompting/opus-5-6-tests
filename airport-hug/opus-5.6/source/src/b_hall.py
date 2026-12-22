import sys,os; sys.path.insert(0,'src/lib')
import bl,bpy,numpy as np,time,math,hall
a=sys.argv[sys.argv.index('--')+1:]; dawn=float(a[0]); views=a[1].split(','); spp=int(a[2]) if len(a)>2 else 48; W,H=(int(a[3]),int(a[4])) if len(a)>4 else (960,540); t0=time.time(); op=float(a[5]) if len(a)>5 else 0.0
bl.reset(); h=hall.Hall(dawn=dawn,doors=op,lamps=1.0-0.45*dawn)
if dawn>0.6: hall.sun(math.radians(5.5),5.5*(dawn-0.6)/0.4,(1.0,0.60,0.28))
# stand-ins for scale
g=bl.principled('g',(.14,.20,.36),.8); y=bl.principled('y',(.80,.50,.07),.8)
hall.boxes('p',[(0,-.18,.89,.42,.26,1.78)],g,.1); hall.boxes('n',[(0,.18,.83,.38,.24,1.66)],y,.1)
s=bl.setup(W,H,spp,thr=0.03); C=dict(side=((5.6,0.1,1.35),(-1,0,1.25),35),wide=((9.5,-13,2.5),(-2.5,4,2.0),22),behind=((0.35,-9.2,1.5),(0,6,1.75),32),doors=((0.0,3.6,0.35),(0,10,1.65),30),board=((5.4,5.4,2.9),(6.2,10.4,3.95),45),rev=((-5.2,0.8,1.5),(4,-1.2,1.4),32),back=((0.4,4.6,1.55),(0,-6,1.4),32))
print('RENDER built',round(time.time()-t0,1),len(bpy.data.objects),'objects')
for v in views:
    p,t,l=C[v]; bl.camera(p,t,l); t1=time.time(); bl.shoot(f'work/hall_{v}.png'); print('RENDER',v,round(time.time()-t1,1))
