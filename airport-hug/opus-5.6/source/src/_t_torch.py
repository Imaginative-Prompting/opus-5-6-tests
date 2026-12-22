import torch, time
print(torch.__version__, torch.backends.mps.is_available())
d=torch.device('mps')
t=time.time()
x=torch.linspace(-12,12,300,device=d)
X,Y,Z=torch.meshgrid(x,x,x,indexing='ij')
f=torch.full_like(X,1e3)
for i in range(60):
    g=torch.sqrt((X-i*0.1)**2+(Y+i*0.05)**2+Z**2)-5
    h=torch.clamp(0.5+0.5*(g-f)/1.0,0,1)
    f=g+(f-g)*h-h*(1-h)
s=f.sum().item()
print('27M pts x60 prims', time.time()-t)
