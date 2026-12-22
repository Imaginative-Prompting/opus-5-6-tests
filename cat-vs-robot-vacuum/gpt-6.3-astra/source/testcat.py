from cat import *
start();paint('bbb59f')
for i in range(12):
    with g(197+400*(i%4),172+295*(i//4),s=1.12):
        head(yaw=i%6*.2,pitch=.48 if i<6 else -.38,gaze=(.68,.34),blink=.82 if i<6 else 0,flat=1 if i>5 else 0,mouth=.6 if i>5 else 0,hiss=True)
save('test/head2.png')
