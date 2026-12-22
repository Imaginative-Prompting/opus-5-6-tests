"""The robot vacuum. Every part is rigid, named, with a material. Body frame: x forward (bumper), y left, z up, origin mid-height."""
import numpy as np
from geo import *
R=.175; ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
EYES=[(8.5,.0150),(-8.5,.0150),(25,.0110),(-25,.0110),(41,.0085),(-41,.0085)]; EYER=.139
FEM=(.130,.115); TIB=(.150,.165); UPA=(.120,.110); FOA=(.130,.120)      # sleeve, extra telescoped length
def build():
    P={}; add=lambda n,m,mat:P.setdefault(n,[]).append((m,mat)); d=np.radians
    # --- top hood
    top=fillet([(.1235,.0372),(.150,.0372),(.1665,.0335),(.1750,.0215),(.1750,.006),(.1710,.006),(.1710,.004)],[0,.01,.012,.012,.002,0,0],5); add('top',lathe(top[::-1],128),'shell'); add('top',lathe([(0,.030),(.1170,.030),(.1235,.030),(.1235,.0372)][::-1][::-1],96),'dark'); add('top',lathe([(.171,.004),(.0,.004)],96),'dark')
    add('top',lathe(fillet([(.1165,.030),(.1165,.0366),(.112,.0372),(0,.0372)],.0015,3),128),'glass'); add('led',lathe(fillet([(.1175,.0345),(.1175,.0368),(.1225,.0368),(.1225,.0345)],.0008,2)[::1],128),'led')
    # lidar turret with a dark slot, and the button
    tc=(-.045,0,0); add('top',move(lathe(fillet([(.047,.036),(.047,.0405),(.0455,.042),(.0455,.0425)],.001,2),64),tc),'shell'); add('turret',move(lathe([(.0415,.042),(.0415,.0515)],64),(0,0,0)),'black'); add('turret',move(rbox((.012,.03,.007),.001),(.034,0,.047)),'lens'); add('top',move(lathe(fillet([(.0455,.0515),(.0462,.0525),(.0462,.0568),(.040,.0590),(0,.0592)],.0025,4),64),tc),'shell')
    for a in range(3): t=2*np.pi*a/3+.5; add('top',move(cyl(.0022,.011,.0003,10),(tc[0]+.0435*np.cos(t),.0435*np.sin(t),.0415)),'shell')
    add('button',move(cyl(.0165,.0026,.0008,48),(.062,0,.0372)),'shell'); add('btnring',move(lathe(fillet([(.0178,.0373),(.0178,.0381),(.0194,.0381),(.0194,.0373)],.0002,1),64),(.062,0,0)),'led'); g=lathe([(.0052,.0399),(.0052,.0402),(.0066,.0402),(.0066,.0399)],40,d(38),d(322)); add('button',move(g,(.062,0,0)),'icon'); add('button',move(rbox((.0062,.0015,.0006),.0002),(.0672,0,.0400)),'icon')
    # --- base chassis, bumper, core
    base=fillet([(.150,-.0350),(.161,-.0350),(.1725,-.0230),(.1745,-.0100),(.1745,.0025),(.168,.0040)],[0,.006,.008,.004,.0015,0],5); add('base',lathe(base,128),'shell'); add('core',lathe(fillet([(.152,-.030),(.156,-.026),(.156,.030),(.150,.034)],.003,3),96),'core')
    for a in np.arange(0,360,7.5): add('core',move(rbox((.004,.0085,.044),.001),(.1555*np.cos(d(a)),.1555*np.sin(d(a)),.004),Rz(d(a))),'metal')
    add('seam',lathe([(.1580,-.0035),(.1592,0),(.1592,.006),(.1580,.0095)],96),'seam')
    bp=fillet([(.1750,-.0225),(.1782,-.0215),(.1800,-.0170),(.1800,.0150),(.1782,.0215),(.1745,.0225)],.003,4); add('bumper',lathe(bp,90,d(-98),d(98)),'bumper')
    for s in (-1,1): a=d(98*s); add('bumper',move(rbox((.0055,.002,.042),.0008),(.1772*np.cos(a),.1772*np.sin(a),0),Rz(a)),'bumper')
    add('bumper',move(rbox((.004,.062,.024),.0018,3),(.1795,0,0)),'black'); add('bumper',move(lathe(fillet([(.0088,0),(.0092,.0030),(.0068,.0034),(.0064,.0015)],.0006,2),40),(.1812,0,0),Ry(np.pi/2)),'metal'); add('lens',move(sphere(.0066,28,12,s=(1,1,.42)),(.1822,0,0),Ry(np.pi/2)),'frontlens')
    for s in (-1,1): add('bumper',move(rbox((.002,.0085,.0055),.001),(.1812,.0205*s,0),Rz(d(3*s))),'lens')
    # --- underside: a height field with the brush well, wheel wells and ribs (built facing up, then turned over)
    def h(x,y):
        mouth=ss(.0375,.0345,np.abs(x+.004))*ss(.100,.097,np.abs(y)); wl=ss(.041,.038,np.abs(x))*ss(.0155,.0135,np.abs(np.abs(y)-.1235)); cs=ss(.0235,.0215,np.hypot(x-.098,y)); lip=np.maximum(ss(.0445,.0425,np.abs(x+.004))*ss(.107,.105,np.abs(y))-mouth,0); r=np.hypot(x,y); rib=.0009*(np.sin(x*900)>0.2)*(np.abs(y)<.075)*(x<-.062)*(x>-.122); ey=np.zeros_like(x)
        for a,q in EYES: ey=np.maximum(ey,ss(q+.0042,q+.0026,np.hypot(x-EYER*np.cos(d(a)),y-EYER*np.sin(d(a)))))
        bat=ss(.0015,.0004,np.abs(np.maximum(np.abs(x+.092)-.040,np.abs(y)-.082))); return .0350+.0022*lip-.040*mouth-.026*wl-.016*cs+rib+.0016*ey-.0010*bat-.004*ss(.150,.1605,r)
    add('base',move(height(h,-.161,.161,-.161,.161,250,250,lambda x,y:np.hypot(x,y)<.1605),(0,0,0),np.diag([1,-1,-1.])),'belly')
    for a,q in EYES:
        c=np.array([EYER*np.cos(d(a)),EYER*np.sin(d(a)),-.0352]); add('eyes',move(sphere(q,30,14,s=(1,1,.50)),c),'eye'); add('base',move(lathe(fillet([(q*1.02,-.001),(q*1.16,-.001),(q*1.16,.0026),(q*1.0,.0030)],.0006,2)[::1],36),c,np.diag([1,-1,-1.])),'metal')
    for x,y in ((-.132,.05),(-.132,-.05),(.06,.09),(.06,-.06),(-.058,.112),(-.058,-.112),(.117,.052),(.117,-.052)): add('base',move(cyl(.0042,.0015,.0004,16),(x,y,-.0338),np.diag([1,-1,-1.])),'metal')
    # roller: bristle fins and rubber blades in a helix
    ro=[]; n=6; L=.184
    for k in range(n):
        t=np.linspace(0,1,40); y=(t-.5)*L; tw=2*np.pi*k/n+1.5*np.abs(t-.5)*2; r0,r1=.0125,.0225 if k%2==0 else .0212; w=.0016 if k%2==0 else .0030; V=[];F=[]
        for i in range(40):
            c,s=np.cos(tw[i]),np.sin(tw[i])
            for (rr,o) in ((r0,-w),(r1,-w*.5),(r1,w*.5),(r0,w)): V.append((rr*c-o*s,y[i],rr*s+o*c))
        for i in range(39):
            for j in range(4): a=i*4+j; b=i*4+(j+1)%4; F+=[(a,a+4,b+4),(a,b+4,b)]
        F+=[(0,1,2),(0,2,3),(156,158,157),(156,159,158)]; add('roller',(np.array(V),np.array(F)),'rubber' if k%2==0 else 'bristle')
    add('roller',move(cyl(.0135,L,.001,28),(0,L/2,0),Rx(np.pi/2)),'black')
    for s in (-1,1): add('roller',move(cyl(.0195,.006,.001,28),(0,s*(L/2+.003)+.003,0),Rx(np.pi/2)),'metal')
    # jaws: hidden in the brush well until it wakes up. two toothed bars
    for nm,sg in (('jawU',1),('jawL',-1)):
        add(nm,rbox((.010,.196,.010),.002),'metal')
        for i in range(11): y=(i-5)*.0174; l=.034 if i%2==0 else .022; add(nm,move(lathe([(.0072,0),(.0060,l*.35),(.0028,l*.8),(0,l)],10),(0,y,-.003),Ry(np.pi+sg*d(58))),'fang')
    for s,nm in ((1,'wheelL'),(-1,'wheelR')):
        add(nm,move(lathe(fillet([(0,-.010),(.030,-.010),(.0325,-.007),(.0325,.007),(.030,.010),(0,.010)],.002,3),48),(0,0,0),Rx(np.pi/2)),'rubber'); add(nm,move(cyl(.018,.0225,.001,28),(0,.01125,0),Rx(np.pi/2)),'metal')
        for a in np.arange(0,360,20): add(nm,move(rbox((.003,.019,.005),.0008),(.0328*np.cos(d(a)),0,.0328*np.sin(d(a))),Ry(-d(a))),'rubber')
    add('caster',move(cyl(.0135,.015,.002,28),(0,.0075,0),Rx(np.pi/2)),'rubber')
    add('side',move(cyl(.0125,.008,.002,28),(0,0,-.004)),'metal')
    for k in range(3):
        a=d(120*k); add('side',move(rbox((.028,.007,.004),.0015),(.020*np.cos(a),.020*np.sin(a),0),Rz(a)),'black')
        for j in range(9): o=(j-4)*.0014; s0=np.array([.032,o*1.0,0]); s1=np.array([.088,o*4.4+.010,-.004+.0008*(j%3)]); q=np.linspace(0,1,6)[:,None]; pts=s0*(1-q)+s1*q+np.array([0,-.006,0])*np.sin(q*np.pi/2); add('side',move(tube(pts,np.linspace(.0010,.0005,6),5),(0,0,0),Rz(a)),'bristle')
    # --- limbs, each segment runs along +z from its joint. sleeve (armour) + telescoping rod
    def seg(nm,L0,L1,w,arm):
        add(nm+'A',lathe(fillet([(0,.004),(w*.80,.004),(w*.95,.018),(w*.70,L0)],.004,3),24),'metal'); add(nm+'A',move(cyl(w*.76,.012,.002,24),(0,0,L0-.010)),'joint')
        o=[(-w*1.02,.020),(-w*.55,.010),(w*.55,.010),(w*1.02,.020),(w*.80,L0*.86),(w*.35,L0*.97),(-w*.35,L0*.97),(-w*.80,L0*.86)]
        for s in ((1,-1) if arm else (1,)): add(nm+'A',move(extrude(o,.007,.0022),(0,(w*.72)*s+(0 if s>0 else 0),0),Rx(np.pi/2)@np.diag([1,1,1.]) if s<0 else Rx(np.pi/2)@np.eye(3)),'shell')
        add(nm+'B',move(cyl(w*.52,L1+.05,.002,20),(0,0,-.05)),'chrome'); add(nm+'A',move(cyl(w*.22,L0*.72,.001,12),(-w*.95,0,L0*.16)),'chrome'); add(nm+'A',move(cyl(w*.33,L0*.38,.001,12),(-w*.95,0,L0*.12)),'metal')
    seg('fem',*FEM,.021,True); seg('tib',*TIB,.0175,True); seg('upa',*UPA,.0185,True); seg('foa',*FOA,.0170,True)
    add('hip',sphere(.0215,28,16),'joint'); add('hip',move(cyl(.0165,.036,.003,28),(0,.018,0),Rx(np.pi/2)),'metal'); add('knee',move(cyl(.0165,.038,.003,28),(0,.019,0),Rx(np.pi/2)),'joint'); add('knee',move(cyl(.0085,.044,.002,20),(0,.022,0),Rx(np.pi/2)),'glow')
    # foot: a steel spike with a splayed toe, points along +z
    add('foot',lathe([(.0095,-.010),(.0135,.004),(.0115,.018),(.0055,.046),(0,.066)],14),'fang'); 
    for a in (0,120,240): add('foot',move(move(lathe([(.0045,0),(.0040,.012),(0,.040)],10),(0,0,0),Ry(d(34))),(.007*np.cos(d(a)),.007*np.sin(d(a)),.006),Rz(d(a))),'fang')
    add('palm',cyl(.0195,.022,.004,28),'joint'); add('palm',move(cyl(.012,.004,.001,24),(0,0,.0205)),'glow'); add('fingA',move(rbox((.013,.015,.052),.004),(0,0,.026)),'metal'); add('fingA',move(rbox((.008,.0155,.040),.003),(.0065,0,.026)),'shell'); add('fingB',move(lathe([(.0066,0),(.0072,.008),(.0058,.024),(.0030,.046),(0,.062)],12),(0,0,0)),'fang'); add('fingB',sphere(.0085,18,10),'joint')
    out={}
    for n,l in P.items(): ms=sorted({m for _,m in l}); v,f=join(*[q for q,_ in l]); mi=np.concatenate([np.full(len(q[1]),ms.index(m)) for q,m in l]); out[n]=(v,f,mi,ms)
    return out
if __name__=='__main__':
    p=build(); np.savez('data/vac_parts.npz',**{f'{n}|{k}':a for n,(v,f,mi,ms) in p.items() for k,a in (('V',v.astype(np.float32)),('F',f.astype(np.int32)),('M',mi.astype(np.int32)),('N',np.array(ms)))}); print(len(p),'parts',sum(len(v[1]) for v in p.values()),'tris')
