from close import *
for i in range(4):
    d.init()
    B(0,0,1920,1080,'ffdc91')
    with G(1920 if i>1 else 0,0,-1 if i>1 else 1,0,1):over([0,1.98,.6,2.66][i],i>1)
    d.save(f'test/c{i}.png')
