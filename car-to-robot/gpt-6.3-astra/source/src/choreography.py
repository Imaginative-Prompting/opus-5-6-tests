camdata=bpy.data.cameras.new('A camera')
cam=bpy.data.objects.new('Dolly',camdata)
sc.collection.objects.link(cam);sc.camera=cam
camdata.clip_start=.033;camdata.clip_end=2000
camdata.lens=45
camdata.dof.use_dof=False
camdata.dof.aperture_blades=9
camdata.dof.aperture_fstop=3.5
def aim(p,t,lens=45,roll=0):
    cam.location=p
    cam.rotation_euler=((V(t)-V(p)).to_track_quat('-Z','Y')@euler(z=roll)).to_euler()
    camdata.lens=lens
    camdata.dof.focus_distance=(V(t)-V(p)).length-.24
camdata.dof.use_dof=True
camdata.dof.aperture_fstop=2.6
bind={k:V(p.location) for k,p in groups.items()}
lamps=[(l,V(l.location)) for l in rig]
def track(f):
    t=f/24
    speed=23.5
    # antiderivative of smoothed braking
    a=1.94;b=5.1
    if t<a:return speed*((a-t)+(b-a)*.5)
    if t>=b:return 0.
    v=(b-t)/(b-a)
    return speed*(b-a)*(v*v*v-.5*v**4)
def pulse(f,a,length):
    u=clamp((f-a)/length)
    return sin(u*pi)**2
def mixq(a,b,t):
    if t<=0:return a
    if t>=1:return b
    return a.slerp(b,t)
def along(a,b,fwd):
    z=(a-b).normalized()
    x=z.cross(fwd).normalized()
    y=z.cross(x)
    return M([x,y,z]).transposed().to_quaternion()
def pose(f):
    def S(*keys):return spline(f,keys)
    def E(a,b):return ramp(f,a,b)
    def H(a,d):return pulse(f,a,d)
    dist=track(f)
    # suspension and the chassis coordinate system
    slide=H(32,79)
    move=V((-.68*E(38,102)+.68,dist,0))
    yaw=S((0,1),(36,-2),(58,-5),(78,-13),(98,-6),(119,0),(135,0))
    base=euler(0,0,yaw)
    brake=E(45,61)*(1-E(62,72))
    rock=sin(f*.44)*.004+sin(f*.205)*.003
    sag=(rock-.013*brake)*(1-E(66,84))
    suspension=euler(.45*brake+rock*20,-brake*.67+rock*13)
    def place(name,s,p,q=unit,k=1.):
        obj=groups[name,s]
        obj.location=move+base@p
        obj.rotation_quaternion=base@q
        obj.scale=(k,k,k) if type(k)!=tuple else k
    for l,p in lamps:l.location=move+p
    def shellpart(name,s,target,q,t,k=1,arc=(0,0,0),rolled=False,inter=None):
        p=bind[name,s]
        if rolled:
            p0=p;q0=unit
        else:
            p0=Z*sag+suspension@p;q0=suspension
        p=lerp(p0,target,t)+mirror(arc,s)*(4*t*(1-t))
        if inter is None:q=mixq(q0,q,t)
        else:
            q=mixq(q0,inter,2*t) if t<=.5 else mixq(inter,q,2*t-1)
        return p,q,lerp(1.,k,t)
    # Pelvis and thorax profiles. Compression on the two contacts is intentionally asynchronous.
    hip=V((S((63,0),(98,.04),(116,-.104),(124,-.251),(134,-.084),(147,-.127),(178,.024),(196,.027),(257,-.032)),
        S((56,.281),(83,.486),(104,.379),(118,.17),(126,.113),(134,.298),(148,.258),(178,.015),(194,.043),(263,.001)),
        S((0,.472),(64,.468),(74,.611),(86,1.31),(99,2.544),(106,2.755),(114,2.588),(119,2.281),(125,1.856),(129,1.914),(135,1.733),(144,1.826),(150,1.816),(169,2.489),(179,2.663),(188,2.577),(202,2.611),(257,2.601))))
    hiprot=euler(S((65,0),(86,-28),(105,-9),(121,3),(135,17),(153,11),(178,0),(260,2)),
                 S((70,0),(108,6),(122,-6),(134,1),(174,1),(255,-1)),
                 S((72,0),(107,13),(123,22),(133,19),(180,22),(269,20)))
    bend=S((64,-17),(79,-25),(93,-13),(104,-7),(113,1),(122,18),(127,26),(130,23),(135,36),(142,28),(151,29),(173,2),(181,-4),(191,2),(208,0),(261,2))
    twist=S((66,0),(84,-4),(100,-11),(118,4),(130,21),(143,18),(158,15),(180,4),(193,8),(226,6),(248,-3),(264,-2))
    lean=S((72,0),(93,-7),(110,4),(122,-9),(134,-4),(143,-5),(174,2),(193,1),(265,0))
    bodyrot=euler(bend,lean,twist)
    rise=E(67,99)
    hipK=.364+.636*E(68,97)
    bodyK=.352+.648*E(66,93)
    body=lerp(V((0,-1.01,.391)),hip+bodyrot@V((0,0,1.003-.152*H(117,44))),E(64,97))
    body.y-=H(64,32)*.45
    place('pelvis',1,hip,hiprot,hipK)
    place('torso',1,body,bodyrot,bodyK)
    # spinning powerplant
    spin=140*E(72,115)+f*4+221*E(151,182)
    powerpos=body+bodyrot@V((0,(-.715-.073*H(149,30))*bodyK,.003))
    place('reactor',1,powerpos,bodyrot@euler(0,spin),.804*bodyK)
    ext=E(86,106)+.043*H(99,12)
    headpos=body+bodyrot@V((0,-.157*ext,.081+.846*ext-.059*H(119,46)))
    gaze=S((86,10),(121,3),(142,14),(149,11),(158,-8),(180,-13),(195,-9),(219,-6),(227,-8),(236,-18),(243,-15),(268,-15))
    nod=S((98,36),(106,22),(115,26),(136,41),(149,29),(157,4),(162,8),(179,1),(187,9),(208,5),(222,7),(235,12),(248,5),(265,7))
    hq=euler(nod,lean*.35+H(222,24)*-5,gaze)
    faceK=bodyK*(.256+.682*ext)
    place('helm',1,headpos,hq,faceK)
    maskpos=headpos+hq@V((0,.014*(1-E(143,157)),-.093*(1-E(143,157))))*faceK
    place('mask',1,maskpos,hq,faceK)
    # monocoque and greenhouse fold onto the back
    for name,t,k,offset,rot in [('canopy',E(64,102),.81,(0,.77,.033),-87),('pan',E(69,102),.53,(0,.457,-.387),-90)]:
        bp,bq,bk=shellpart(name,1,body+bodyrot@V(offset),bodyrot@euler(rot),t,k,(0,.5,.36),False,euler(-46))
        if name=='pan':bp.z=max(bp.z,.18+bk*1.952*abs((bq@Y).z))
        place(name,1,bp,bq,bk)
    for s in [-1,1]:
        def sp(x=0,y=0,z=0):return V((s*x,y,z))
        def R(x=0,y=0,z=0):return euler(x,s*y,s*z)
        def lift(pos,q,x,y,z):return pos+q@sp(x,y,z)
        def stage(name,target,q,t,k=1,arc=(0,0,0),inter=None):
            part=shellpart(name,s,target,q,t,k,arc,False,inter)
            place(name,s,*part)
            return part[0]
        def link(id,a,b,r):
            d=b-a
            place('strut'+str(id),s,a,align(d),(r,r,d.length+.001))
        delay=(1+s)*1.62
        # Front clip parts spread and mesh with the clavicles
        a=E(63+delay,99+delay)
        lock=1-E(98,116)
        spread=H(143,36)
        nose=lift(body,bodyrot,.636+.13*lock+.042*spread,-.347-.084*lock,.152+.127*lock)
        nq=bodyrot@R(9+lock*15,-16-8*lock-2*spread,18+9*lock)
        nosepos=stage('prow',nose,nq,a,1,(.182,-.237,.191),R(-31,-8,14))
        link(0,nosepos,lift(body,bodyrot,.453*bodyK,0,.115),.815*bodyK)
        stage('bonnet',lift(body,bodyrot,.719,.154,.378),bodyrot@R(12,-23,27),E(61+delay,104),.923,(.247,-.265,.476),R(-27,-43,18))
        # window wings
        wing=1-E(105,151)
        doorpos=stage('door',lift(body,bodyrot,1.05,.671,.581-.292*H(117,71)),bodyrot@R(68-14*wing,34+8*wing+22*H(117,75),-15),E(58+delay,105),.917,(.749,.129,.683),R(27,52,-15))
        link(1,doorpos+sp(-.07,0,.012),lift(body,bodyrot,.657*bodyK,.284,.217),bodyK*.964)
        spoilerpos=stage('spoiler',lift(body,bodyrot,.736,.938,.464),bodyrot@R(10,-58,24),E(73+delay,103),.943,(.302,.272,.409))
        link(2,spoilerpos,lerp(sp(.571,2.04,.683),lift(body,bodyrot,.434,.33,.233),E(76,106)),.61)
        # extending leg. ankle IK, solve a two link mechanism toward the running pose
        left=s<0
        land=118 if left else 132
        L=lift(hip,hiprot,.472*hipK,0,-.012)
        ay=-.728 if left else .699
        ax=.961 if left else 1.024
        ankle=sp(ax+H(84,land-84)*.204,ay+.273*(1-E(95,land)),.342)
        h=S((63,.0),(82,.087),(99,.945),(105,1.031),(land-5,.567),(land,0),(land+5,0))
        if not left:h+=.219*H(103,26)
        ankle.z+=max(h,0)
        ankle.y+=.766*(1-E(90,land)) if left else .521*(1-E(81,land))
        footq=R((-22 if left else 18)*(1-E(106,land))+(6 if left else -5)*H(land-6,6),0,17+(6 if left else -4))
        to=ankle-L
        d=clamp(to.length,.16,2.547);to.normalize()
        front=sp(.515,-1,0)
        pole=(front-to*front.dot(to)).normalized()
        alongd=(1.25**2-1.30**2+d*d)/(2*d)
        knee=L+to*alongd+pole*sqrt(max(.0,1.25**2-alongd**2))
        deploy=E(78,102+delay)
        knee=lerp(lift(hip,hiprot,.449,.624,-.02),knee,deploy)
        knee.x+=.415*s*H(79,25)
        ankle=lerp(sp(.53,1.836,.406),ankle,E(85,107+delay))
        thighq=along(L,knee,sp(0,0,1).lerp(front,deploy))
        shinq=along(knee,ankle,sp(.051,0,1).lerp(front,deploy))
        kt=.439+.561*E(77,103)
        ks=.441+.559*E(80,108)
        place('thigh',s,L,thighq,(kt,kt,(L-knee).length/1.25))
        place('shin',s,knee,shinq,(ks,ks,(ankle-knee).length/1.3))
        place('foot',s,ankle,footq,ks)
        deckpos=stage('tail',lift(L,thighq,.023,-.319,-.616),thighq@R(90,0,4),E(77,109),.774,(.221,.184,.395),R(66,-34,8))
        link(3,deckpos,L.lerp(knee,.517),kt)
        bootpos=stage('boot',lift(ankle,footq,0,-.216,-.072),footq@R(0,0,180),E(81,land-4),.681,(.092,.177,.501),R(-53,7,83))
        link(4,bootpos,ankle,ks*.88)
        # shoulder-elbow and wrist swing in response to landing
        ka=.281+.719*E(72,95)
        kf=.247+.753*E(77,100)
        kh=.251+.749*E(80,104)
        joint=lift(body,bodyrot,bodyK*(1.313+.074*H(96,50)),.055,bodyK*(.278+.102*H(160,26)))
        ao=S((60,84),(81,58),(98,52),(110,36),(123,18),(134,37),(149,27),(165,31),(178,20),(191,26 if left else 21),(212,23 if left else 20),(240,26 if left else 22),(268,24 if left else 23))
        arx=S((69,42),(83,21),(100,16),(113,3),(124,-19 if left else 31),(136,-30 if left else 36),(147,-24 if left else 31),(164,9 if left else 3),(178,5 if left else 1),(195,14 if left else 6),(251,9 if left else 12))
        aq=mixq(R(86,0,0),euler(arx,-s*ao,twist+s*5),E(71,96))
        elbow=joint+aq@V((0,0,-.964))*ka
        fox=S((70,46),(93,-44),(103,-66),(119,-38),(132,-47 if left else 4),(142,-39 if left else 7),(153,-43 if left else -8),(168,-67 if left else -32),(183,-21 if left else -18),(193,-41 if left else -26),(218,-34 if left else -18),(244,-29 if left else -21),(264,-29 if left else -21))
        fo=S((77,35),(101,52),(118,21),(133,4 if left else 22),(149,2 if left else 14),(166,-22 if left else 6),(182,-4),(196,-11 if left else -5),(235,-7),(262,-6))
        fq=mixq(R(83,0,0),euler(fox,-s*fo,twist-s*7),E(76,98))
        wrist=elbow+fq@V((0,0,-.929))*kf
        wq=fq@R(7-18*H(157,25),-3,6+16*H(156,22))
        place('arm',s,joint,aq,ka)
        place('fore',s,elbow,fq,kf)
        place('hand',s,wrist,wq,kh)
        sillpos=stage('sill',lift(elbow,fq,.258,0,-.422),fq@R(84,3,14),E(68+delay,99+delay),.555,(.395,.127,.389),R(13,-44,9))
        link(5,sillpos,elbow.lerp(wrist,.42),kf*.84)
        # inward rotation of the knuckles
        grip=clamp(.73-.63*E(92,117)+.32*E(119,143)-.245*E(151,164)+.827*E(164+delay,178+delay))
        for j in range(4):
            knuckle=wrist+wq@sp(.047,-.162+j*.106,-.321)*kh
            q=wq
            for k in range(3):
                q=q@R((j-1.5)*-5*(1-grip) if k==0 else 0,[8+grip*73,14+grip*68,13+grip*56][k],0)
                place('digit%d%d'%(j,k),s,knuckle,q,kh)
                knuckle=q@V((0,0,-[.145,.107,.102][k]))*kh+knuckle
        place('thumb',s,wrist+wq@sp(-.062,-.201,-.139)*kh,wq@R(-11+grip*35,42,-27*grip),kh)
        for sidewheel in ['front','rear']:
            isfront=sidewheel=='front'
            if isfront:
                target=lift(joint,aq,.318,.083,.145)
                q=aq@R(0,-6,4+14*E(68,99))
                t=E(65+delay,96+delay)
                arc=(.24,-.135,.315)
            else:
                target=lift(knee,shinq,.334,.06,-.61)
                q=shinq@R(0,6,8)
                t=E(78+delay,108+delay)
                arc=(.225,.225,.145)
            pos,orient,k=shellpart(sidewheel+'rim',s,target,q,t,1,arc,True)
            place(sidewheel+'axle',s,pos,orient)
            link(6 if isfront else 7,pos-orient@sp(.17,0,0),joint if isfront else knee.lerp(ankle,.51),.98)
            roll=-dist/.397+(5.1 if isfront else -2.1)*E(78,118)
            place(sidewheel+'rim',s,pos,orient@Q(X,roll))
            archpos=pos+orient@Z*.224+(Z*sag+suspension@bind[sidewheel+'arch',s]-bind[sidewheel+'arch',s])*(1-t)
            place(sidewheel+'arch',s,archpos,orient)
    sourcecam(f,move)
def sourcecam(f,move):
    def S(*keys):return spline(f,keys)
    az=S((0,16),(21,34),(47,66),(57,64),(76,42),(96,13),(122,-23),(141,-34),(166,-29),(196,-15),(216,-8),(247,-16),(265,-22))
    height=S((0,.561),(22,.841),(48,1.342),(64,.784),(88,.88),(109,1.169),(134,.682),(149,.605),(181,.792),(216,1.066),(252,2.911),(265,3.597))
    radius=S((0,7.468),(22,7.691),(48,7.036),(64,6.669),(78,6.59),(93,7.679),(108,9.342),(126,8.651),(142,8.24),(162,8.978),(182,10.038),(201,9.946),(219,8.661),(242,5.052),(264,3.986))
    z=S((0,.567),(33,.591),(58,.658),(69,.916),(81,1.587),(101,2.968),(108,2.87),(121,2.293),(136,1.962),(151,1.986),(177,2.623),(198,2.528),(215,2.838),(242,4.024),(264,4.363))
    y=S((0,-.413),(33,-.191),(58,-.088),(79,-.429),(105,-.118),(130,-.178),(165,-.048),(196,.015),(225,-.141),(262,-.429))
    roll=S((0,-2),(32,1),(63,4),(92,-1),(117,-4),(139,1),(176,-1),(215,0),(260,2))
    lens=S((0,58),(18,50),(48,44),(62,42),(80,36),(98,31),(122,32),(142,33),(172,37),(192,37.4),(219,35),(242,38),(264,43))
    z+=.188*pulse(f,119,73)
    lens-=2.061*pulse(f,124,60)
    off=V((sin(rad(az))*radius,-cos(rad(az))*radius,height))
    p=move+off
    target=move+V((0,y,z))
    # damped response of the camera mount
    shake=sum((amp*exp(-max(0,f-start)/dur)) if f>=start else 0 for start,amp,dur in [(65,.038,4),(88,.021,4),(118,.147,5),(132,.192,5.5),(175,.046,4)])
    tremor=.013*(1-ramp(f,51,92))+.009
    p+=V((sin(f*.423),sin(f*.246),sin(.727*f)))*tremor
    target+=V((sin(f*2.36)*.7,.34*cos(f*1.6),cos(f*2.04)))*shake
    lens*=1-.062*ramp(f,11,37)-.073*ramp(f,86,118)+.135*ramp(f,206,246)
    aim(p,target,lens,roll+shake*3.6*sin(f*1.3))
    camdata.dof.focus_distance=(target-p).length-S((0,1.24),(55,.325),(84,.65),(120,.3),(178,.445),(213,.371),(264,.069))
