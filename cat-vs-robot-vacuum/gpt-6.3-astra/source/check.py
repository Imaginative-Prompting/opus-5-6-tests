from cat import *
start(2100,1600,1)
paint('bba084')
for i in range(16):
    with g(337+513*(i%4),362+399*(i//4),s=.526):
        seg((-633,0),(295,0),'774455',2)
        if i<4:stand(.05*i,None if i<2 else i*.18,reach=i==1,yaw=.93 if i else .24,raiseP=(164,-151,-.5) if i==1 else None)
        else:run(i*.04,(i-4)/12)
save('test/body.png')
