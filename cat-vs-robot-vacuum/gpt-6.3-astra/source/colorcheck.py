import cv2, subprocess, numpy as np
cv2.setNumThreads(1)
for j in [98,254,352,420,541,765,888,1322,1494]:
 data = subprocess.check_output(['ffmpeg','-v','error','-ss',str(j/24),'-threads','6','-i','out/film.mp4','-frames:v','1','-vf','scale=in_range=limited:out_range=full:in_color_matrix=bt709','-f','rawvideo','-pix_fmt','bgr24','-'])
 y=np.frombuffer(data,np.uint8).reshape(1080,1920,3)
 x=cv2.imread('frames/%05d.jpg'%j)
 ex=cv2.absdiff(x,y).mean(axis=(0,1))
 bias=y.mean(axis=(0,1))-x.mean(axis=(0,1))
 print(j,'mae',ex.round(2),'bias',bias.round(2),flush=True)
 if j in [352,1322,541]:cv2.imwrite('test/col%d.png'%j,y)
