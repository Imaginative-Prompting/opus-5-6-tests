from embrace import *
import draw as d
import sys
for n,t in enumerate(map(float,sys.argv[1:])):
    d.init()
    B(0,0,1920,1080,L(0,0,0,1080,'64889a','ffffc5','bd996d'))
    rod(0,975,1920,975,'212148',2)
    hug(t)
    d.save('test/b%d.png'%n)
