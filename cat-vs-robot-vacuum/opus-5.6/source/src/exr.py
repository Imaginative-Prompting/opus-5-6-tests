"""Minimal reader for Blender's ZIP-compressed multilayer EXR (scanline, half/float/uint)."""
import numpy as np, struct, zlib
def read(path,want=('Combined.R','Combined.G','Combined.B','Depth.Z','Vector.X','Vector.Y','Vector.Z','Vector.W')):
    b=open(path,'rb').read(); mg,ver=struct.unpack('<II',b[:8]); assert mg==20000630,'not an EXR'; multi=bool(ver&0x1000); p=8; parts=[]
    def cs(p): e=b.index(0,p); return b[p:e].decode(),e+1
    while True:
        H={}
        while b[p]!=0: n,p=cs(p); t,p=cs(p); s=struct.unpack('<i',b[p:p+4])[0]; H[n]=(t,b[p+4:p+4+s]); p+=4+s
        p+=1
        if not H: break
        parts.append(H)
        if not multi: break
    out={}; tabs=[]
    for H in parts:
        c=H['channels'][1]; q=0; ch=[]
        while c[q]!=0: e=c.index(0,q); nm=c[q:e].decode(); ch.append((nm,struct.unpack('<i',c[e+1:e+5])[0])); q=e+17
        x0,y0,x1,y1=struct.unpack('<4i',H['dataWindow'][1]); W,Ht=x1-x0+1,y1-y0+1; cmp_=H['compression'][1][0]; nl={0:1,2:1,3:16}[cmp_]; nb=(Ht+nl-1)//nl; off=np.frombuffer(b,'<u8',nb,p); p+=8*nb; tabs.append((ch,W,Ht,y0,cmp_,nl,off,H.get('name',('',b''))[1].decode()))
    for ch,W,Ht,y0,cmp_,nl,off,pn in tabs:
        sz=[4 if t!=1 else 2 for _,t in ch]; row=sum(sz)*W; st=np.cumsum([0]+[s*W for s in sz]); pick={}
        for i,(nm,t) in enumerate(ch):
            for w in want:
                if (nm if '.' in nm and nm.split('.')[-2] in w else pn+'.'+nm).endswith(w): pick[i]=w; out[w]=np.empty((Ht,W),np.float32)
        if not pick: continue
        for o in off:
            o=int(o)+(4 if multi else 0); y,n=struct.unpack('<ii',b[o:o+8]); y-=y0; L=min(nl,Ht-y); raw=L*row; d=b[o+8:o+8+n]
            if cmp_ and n<raw: a=np.frombuffer(zlib.decompress(d),np.uint8).copy(); a[1:]-=128; a=np.add.accumulate(a,dtype=np.uint8); h=(raw+1)//2; r=np.empty(raw,np.uint8); r[0::2]=a[:h]; r[1::2]=a[h:]
            else: r=np.frombuffer(d,np.uint8,raw)
            r=r.reshape(L,row)
            for i,w in pick.items(): out[w][y:y+L]=np.ascontiguousarray(r[:,st[i]:st[i+1]]).view({0:'<u4',1:'<f2',2:'<f4'}[ch[i][1]]).astype(np.float32)
    return out
