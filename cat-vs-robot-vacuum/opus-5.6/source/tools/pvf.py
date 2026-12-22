import sys,os; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R); sys.path.insert(0,'src'); import film,edit,cv2
s=edit.shot(sys.argv[1]); d=f'data/prevframes/{s.name}'; os.makedirs(d,exist_ok=True); i,ims=film.frames(s,640,360,threads=3)
for k,m in zip(i,ims): cv2.imwrite(f'{d}/f{k+1:04d}.jpg',m[...,::-1],[1,88])
for x in os.listdir(d):
    if int(x[1:5])>s.n: os.remove(f'{d}/{x}')
print(s.name,len(ims))
