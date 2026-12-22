from faces import *

# Both coats use the same construction, with a different facing and lining
navy=['171d35','212945','28405a','396079','688694','ffa75e']
red=['532039','8d243a','c2323d','ed5345','ff8260','ffc261']
def pal(dad):
    return navy if dad else red
def palm(x,y,a=0,s=1,flip=1,dad=False,grip=0,spread=0,shade=0):
    # wrist origin, digits articulated from the palm
    with G(x,y,s,a,s*flip):
        shade1,shade2,shade3=('e78b63','ffbc79','ffda91') if dad else ('ffb282','ffd094','ffe3ab')
        bd='753043'
        sa='cc654f' if dad else 'e47a5c'
        # Thumb
        P([(-5,12),(16,-1,13,-17,19,-22),(26,-28,36,-29,42,-33-9*spread),(48,-34-9*spread,50,-29-9*spread,47,-24-9*spread),(43,-18-9*spread,38,-14,32,-11),(28,6),(21,12)],L(20,-29,27,-6,shade1,sa),bd,1.45)
        # palm
        shape='M-3 -14 Q5 -13 16 -19 Q26 -22 35 -19 L42 -12 L40 14 Q36 24 19 19 L7 16 Q-8 16 -11 5 Q-15 -10 -3 -14 Z'
        P(shape,L(7,-17,10,22,shade3,shade1,sa),bd,1.35)
        for i,(length,y0) in enumerate([(30,13),(37,4),(42,-5.4),(38,-14)]):
            with G(31+(i==2)*2,y0,1,(1.5-i)*(.062+.15*spread)+grip*(i-1)*.115):
                f=grip*(.72+.14*i)
                kn=length*(.58-.18*f)
                tip=length*(1-f*.34)
                dy=4*f+1
                dep=(12 if i!=3 else 8)*f
                outline=[(-4,-4),(kn*.5,-5.6,kn-5,dy-5.8,kn,dy-5),(tip-1,dep-5),(tip+5,dep-4,tip+5,dep+3,tip,dep+4),(kn-1,dy+5),(-1,4)]
                P(outline,L(2,-5,0,5,shade2,shade1,'e48b6a' if i==0 else shade1),bd,1.24)
                line([(kn,dy-4),(kn-2,dy-3,kn-1,dy)],sa,1)
                E(tip-2.3,dep-.9,3.9,2.5,'ffddae99',r=.4*f)
                if dad:
                    line([(-6,-1),(-2,-3,2,-2)],'ad4e49',1)
                if dad and i==1 and not shade:
                    line([(7,-4),(9,0,7,4)],'9f4737',5.8)
                    line([(6,-4),(8,0,6,4)],'ffc24a',4.8)
                    line([(6,-4),(7,-2,7,0)],'fffda7',2.6)
        if dad:
            line('M3 -3 Q12 -4 22 -11 M9 5 Q18 6 25 4 M16 15 L22 14','b550467f',1)
            E(20,1,1.3,1.5,'ae473b8c')
        line('M12 -16 Q19 -20 28 -19',shade3,1.7)
        
def sleeve(x,y,X,Y,r1,r2,dad,elbow=0,cuff=False,squeeze=0,far=False):
    # shoulder to elbow, or elbow to cuff
    d=hypot(X-x,Y-y)
    c0,c1,c2,c3,c4,c5=pal(dad)
    if far:c2,c3,c4,c5=c1,c2,c3,c4
    with G(x,y,1,atan2(Y-y,X-x)):
        k=squeeze
        outline=[(-r1*.66,-r1*.54),(-r1*.42,-r1*1.04,0,-r1*1.1,d*.3,-r1*.95),(d*.67,-r2*.98-8,d*.72,-r2*.95),(d*.81,-r2-3-4*k,d*.83,-r2*.92),
        (d*.96,-r2*1.14,d+2,-r2*.92)]
        if cuff:outline+=[(d+10,-r2*.37,d+7,r2*.88)]
        else:outline+=[(d+r2*.82,-r2*.68,d+r2*1.04,r2*.67,d+3,r2*.94)]
        outline+=[(d*.81,r2*1.24,d*.7,r2),(d*.63,r2+6,d*.48,r2+7),(d*.18,r1*1.16,-5,r1),(-r1*.64,r1,-r1*.99,0,-r1*.66,-r1*.54)]
        P(outline,L(0,-r1,0,r1,c3,c2,c2,c1),c0,2.6)
        with clipped(outline):
            P([(d*.21,-r1),(d*.71,-r2-9,d+24,-r2+3),(d*.57,-r2,d*.29,-r1*.45),(d*.54,-r1*.66)],c4+'70')
            P([(-r1,.32*r1),(d*.1,r1*.7,d*.51,r2*.7),(d*.42,r2*.35),(d*.62,r2*.78,d*.74,r2*.55),(d*.52,0),(d,r2*.82,d+54,-r2*.3),(d+40,2*r2),(-r1,2*r1)],c1+'a9')
            P([(d*.69,-r2),(d*.76,-r2+11+k*19,d*.9,-1),(d*.81,-r2,d*.94,-r2),(d*.83,-r2*.96)],c1+'cc')
            P([(d*.43,r2+7),(d*.69,r2*.67,d*.63,0),(d*.7,r2*.33+11*k,d*.74,r2+3)],c1+'ab')
            line([(d*.71,-r2-2),(d*.75,-r2+9+k*8,d*.79,-r2+15+k*9)],c0+'95',1.4)
            if not cuff:
                line([(5,-r1-4),(26,0,10,r1+2)],c0+'b3',1.6)
                dash([(10,-r1-4),(31,0,15,r1+2)],c4+'80',1.4,(4,4))
                line([(-r1*.65,-r1*.6),(-r1*.21,-r1*1.1,d*.34,-r1*.94)],c5,4)
            else:
                dash([(0,r1*.54),(d*.22,r1*.86,d*.73,r2*.71,d,r2*.53)],c4+'6c',1.3,(4,4))
        if cuff and r2<122:
            with G(d-9,0,1,-.05):
                B(-9,-r2-1,25,r2*2+5,L(0,-r2,0,r2,c3,c2,c1),c0,2.2,5)
                dash([(-5,-r2+2),(-5,r2)],c4,1,(3,4))
                E(6,10,5.3,5.8,c0)
                E(6,9,3.4,4.3,L(3,8,10,12,'ffd784','973c35'))
def arm(A,E1,W,ang,dad,grip=0,spread=0,flip=1,far=False,hand=True,fore=True):
    r=53 if dad else 44
    W1=vadd(W,pol(-14,atan2(W[1]-E1[1],W[0]-E1[0])))
    sleeve(*A,*E1,r,r*.92,dad,squeeze=grip,far=far)
    if hand:
        rod(*W1,*W, "a54d48",29)
        rod(*W1,*W, "e78b63" if dad else "ffb282",26)
        palm(*W,ang,1.11 if dad else .96,flip,dad,grip,spread,far)
    if fore:sleeve(*E1,*W1,r*.91,r*.66,dad,cuff=True,squeeze=grip,far=far)
def leg(hip,ank,lift,dad,far=False):
    # flex the knee towards the direction of travel 
    x,y=hip
    X,Y=ank
    d=hypot(X-x,Y-y)
    s=(1 if dad else -1)
    bend=math.sqrt(max(0,((407 if dad else 360)*.5)**2-(d/2)**2))
    bend=min(136,max(12,bend))
    knee=((X+x)*.5+s*(Y-y)/d*bend,(y+Y)*.5-s*(X-x)/d*bend)
    colors=('161d33','222940','343f55','505369') if dad else ('201c36','2b2744','3a3555','5c5270')
    i,j,k,l=colors
    if far:l,k,j=k,j,i
    with G(X,Y,s,lift if dad else -lift,1):
        P('M-26 -30 L18 -30 L22 -6 Q29 6 56 11 Q71 12 72 26 L-30 26 L-32 10 Z',L(2,-12,7,21,'633544','93413d','512535') if dad else L(0,-25,0,19,'b04939','ed8956','bb4a3f'),i,2.1)
        P('M-31 18 Q26 24 72 19 L74 26 Q65 32 10 32 L-32 29 Z','24192e' if dad else 'ffdfa2',i,2)
        P('M31 12 Q54 5 67 16 L48 15','ffcf9255')
        line('M24 2 L16 7 M30 6 L23 10','f8bd85',2)
    for a,b,start,end,is_low in [(hip,knee,53,39,False),(knee,ank,40,30,True)]:
        start*=1 if dad else .89
        end*=1 if dad else .91
        ll=hypot(*sub(a,b))
        with G(*a,1,atan2(b[1]-a[1],b[0]-a[0])):
            sh=[(-16,-start*.93),(ll*.45,-start-2,ll*.67,-end),(ll*.79,-end-5,ll*.86,-end),(ll*.92,-end-5,ll,-end-2)]
            if is_low:sh +=[(ll+8,1,ll,end+3)]
            else:sh +=[(ll+29,-end*.5,ll+35,end*.59,ll,end)]
            sh+=[(ll*.91,end+5,ll*.83,end),(ll*.72,end+7,ll*.53,start*.81),(ll*.42,start+5,-8,start),(-41,start*.9,-49,-start*.7,-16,-start*.93)]
            P(sh,L(0,-start,0,start,l,k,j))
            line(sh[:-1],i,2.2)
            P([(ll*.15,-start*.9),(ll*.71,-end-1),(ll*.44,-end*.56),(ll*.73,-end*.77),(ll*.89,-end*.78),(ll*.53,start*.45)],j+'95')
            P([(ll*.84,end),(ll*.97,2,ll*.65,-end*.85),(ll,-end*.6,ll,end*.81)],i+'8a')
            if is_low:
                line([(ll-6,-end-2),(ll+2,2,ll-6,end+1)],i,1.6)
                line([(4,-start*.8),(18,-start*.85,32,7),(26,-11,26,-16)],i+'99',2)
def scarf(x,y,s=1,r=0,wind=0):
    # wrapped yellow wool, knot at nape
    with G(x,y,s,r):
        P('M-98 40 L-83 1 Q-97 -26 -81 -53 Q-53 -75 53 -45 Q102 -41 112 -6 Q123 11 98 34 Q90 53 89 61 Q22 100 -76 82 Z',L(-15,-47,7,78,'ffec94','ffb734','e56b27','993035'),'832938',4)
        P('M-83 -37 Q-76 -57 -62 -58 Q-63 4 92 13 Q36 38 -32 6 Q-56 -3 -83 -37','ffd258')
        P('M-83 -17 Q-45 45 107 19 Q7 83 -58 54 L-39 48 Q-70 25 -83 -17','a83732b0')
        P('M-98 6 Q-27 45 109 23 Q42 49 -15 44 L-1 52 Q-86 53 -98 6','ffb136')
        line('M-76 -43 Q-24 21 110 3','cc5127',3)
        line('M-92 3 Q-56 76 100 38','ffcb49',4)
        line('M85 -36 Q113 -20 116 5 L106 20','ffe98b',6)
def frontal(dad,c=0,raise_arm=0,wind=0):
    # shoulders, chest and turned collar of the coat in portrait coordinates
    c0,c1,c2,c3,c4,c5=pal(dad)
    with G(0,0,1 if dad else .91,0,1):
        sh='M-341 850 Q-336 561 -370 407 Q-386 302 -316 259 Q-213 212 -119 191 Q0 163 111 187 Q190 199 254 229 Q324 269 343 404 L353 872 Z'
        P(sh,L(-185,248,230,661,c3,c2,c1,c2),c0,4)
        with clipped(sh):
            P('M-347 374 Q-321 308 -259 281 L-208 543 L-189 332 Q-133 531 -213 724 L-221 616 L-279 740 L-301 525 Z',c1+'bb')
            P('M118 374 L265 262 Q297 205 387 352 L382 559 L315 371 L324 496 L273 483 L230 520 Z',c1+'99')
            P('M-310 289 Q-233 232 -100 236 Q-92 242 -55 274 Q-225 250 -310 289',c4+'94')
            line('M-223 260 Q-261 382 -229 523 M198 547 L244 383',c0,2.6)
            dash('M-214 265 Q-246 388 -221 517',c4,1.7,(7,6))
        if dad:
            P('M-102 168 L135 196 L94 711 L-141 280 Z',L(-72,183,27,541,'987362','d49c76','ffdc9a'),c0,4)
            for i in range(16):line([(-72+i*13,209),(-94+i*13,343,-60+i*12,548)],'91464875',2.3)
        P('M-96 42 Q-82 153 -126 187 Q-20 218 90 214 L86 62 Z',L(-59,141,7,227,'812e40','c1614f','f39b68'),ink,4)
        P('M-92 83 Q-67 187 83 216 L105 118 Z','71233795')
        P('M131 172 Q194 178 244 271 L183 297 L223 341 L79 607 L121 283 L77 223 Z',L(137,201,180,405,c4,c3,c2),c0,4)
        P('M133 174 L112 279 L78 225 L84 169 Z',c1,c0,3.5)
        P('M170 313 L216 346 L144 449 L194 348 Z',c1)
        line('M139 177 Q204 197 243 270',c5,6)
        P('M-114 131 Q-197 157 -231 253 L-139 289 L-193 341 L91 686 L49 433 L-78 238 Z',L(-217,187,-61,443,c3,c2,c3),c0,4.3)
        P('M-114 143 L-66 238 L63 463 Q-153 283 -139 205 Z',c1,c0,3)
        P('M-180 344 L-100 286 L-83 310 L-127 306 Z',c1)
        P('M-220 239 L-135 269 L-187 231 L-119 153 Q-174 184 -220 239',c4+'a0')
        dash('M-209 247 L-127 281 M-170 340 L57 594 M211 341 L104 552',c4,2,(8,6))
        E(-29,456,12,14,c1,c0,3)
        E(-30,453,7,8,'d3814a')
        if not dad:scarf(0,213,1.23,-.08,wind)
        else:
            P('M-91 165 Q-14 215 91 190 L107 230 Q8 274 -77 212 Z','ddaa7c','77454b',2)
            for i in range(18):rod(-73+i*10,185+.28*i*(22-i),-68+i*10,201+.29*i*(22-i),'a16a5d',3)
