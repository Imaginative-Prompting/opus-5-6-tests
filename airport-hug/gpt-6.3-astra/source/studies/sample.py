import draw as d
from terminal import *
from embrace import *
d.init()
windows(19)
d.blur(2)
hug(.8)
d.save('test/v.png')
d.init()
door_base(1)
doors(2)
d.blur(4)
with G(1055,493,-1.09,0,1.09):
    frontal(False)
    girl()
d.save('test/m.png')
d.init()
with G(0,227,1.35):windows(9)
d.blur(14)
with G(793,485,1.57):
    frontal(True)
    father(ache=.3)
d.save('test/q.png')
