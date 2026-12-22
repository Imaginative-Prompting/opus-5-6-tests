import math,json
from PIL import Image,ImageDraw,ImageFont
a=math.radians(28.91)
def loc(p):
    x=(p[0]+73.98545)*84447
    y=(p[1]-40.75793)*111052
    return round(x*math.cos(a)-y*math.sin(a),2),round(-x*math.sin(a)-y*math.cos(a),2)
db=[]
for b in json.load(open('data/ny.json')):
 for ring in b['the_geom']['coordinates']:
    pts=list(map(loc,ring[0][:-1]))
    h=round(float(b.get('height_roof') or 55)*.3048,1)
    x=sum(p[0] for p in pts)/len(pts)
    z=sum(p[1] for p in pts)/len(pts)
    if abs(x)<690 and abs(z)<870:
        db.append([round(x),round(z),h,pts,b['bin']])
db.sort(key=lambda b:abs(b[0])*.9+abs(b[1]))
json.dump(db,open('data/b.json','w'),separators=(',',':'))
im=Image.new('RGB',(1260,1850),'#17191f')
d=ImageDraw.Draw(im)
def uv(x,z): return (630+x*3,840+z*3)
f=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',11)
for i,(x,z,h,pts,id) in enumerate(db):
 if abs(x)>270 or abs(z)>390:continue
 col=(int(45+min(h,205)*.4),78,100)
 d.polygon([uv(*p) for p in pts],fill=col,outline='white')
 d.text(uv(x,z),str(i)+'\n'+str(int(h)),font=f,anchor='mm',align='center',fill='yellow')
for x in range(-200,211,20):
 d.line([uv(x,-280),uv(x,340)],'#435061')
 d.text(uv(x,0),str(x),font=f)
for z in range(-280,340,20):
 d.line([uv(-210,z),uv(210,z)],'#435061')
 d.text(uv(0,z),str(z),font=f)
im.save('checks/map.png')
