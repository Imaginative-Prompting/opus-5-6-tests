from PIL import Image
def grid(w,h,cols,rows,paths,name,rect=None):
 o=Image.new('RGB',(cols*w,h*rows))
 for i,p in enumerate(paths):
  im=Image.open('checks/f'+p+'.jpg')
  if rect:im=im.crop(rect)
  im.thumbnail((w,h));o.paste(im,(i%cols*w,i//cols*h))
 o.save('checks/'+name+'.jpg',quality=94)
grid(573,323,3,3,['start','down','base','intersection','ride','in','brake','chase0','later'],'finseq')
grid(386,378,4,2,['walk'+str(j) for j in range(8)],'walkseq',(400,540,1010,1080))
grid(407,305,3,2,['brake']+['chase'+str(j) for j in range(5)],'chaseseq',(280,129,1640,1080))
