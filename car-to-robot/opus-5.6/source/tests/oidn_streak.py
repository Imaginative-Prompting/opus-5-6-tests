"""does the denoiser erase hair-thin sparks?  synthetic 16 spp streaks -> OIDN (library that ships with Blender) -> surviving energy"""
import ctypes as C, numpy as np, glob, cv2
L = C.CDLL(sorted(glob.glob('/Applications/Blender.app/Contents/Resources/lib/libOpenImageDenoise.2*.dylib')+glob.glob('/Applications/Blender.app/Contents/Resources/lib/libOpenImageDenoise.dylib'))[0])
for n in ('oidnNewDevice', 'oidnNewFilter', 'oidnNewBuffer', 'oidnGetBufferData'): getattr(L, n).restype = C.c_void_p
dev = C.c_void_p(L.oidnNewDevice(1)); L.oidnCommitDevice(dev); W, H = 640, 360
def den(img, alb=None, nrm=None):
    f = C.c_void_p(L.oidnNewFilter(dev, b'RT')); out = np.zeros_like(img); keep = []
    def setim(n, a): L.oidnSetSharedFilterImage(f, n, a.ctypes.data_as(C.c_void_p), 3, C.c_size_t(W), C.c_size_t(H), C.c_size_t(0), C.c_size_t(0), C.c_size_t(0)); keep.append(a)
    setim(b'color', img); setim(b'output', out)
    if alb is not None: setim(b'albedo', alb); setim(b'normal', nrm)
    L.oidnSetFilterBool(f, b'hdr', C.c_bool(True)); L.oidnCommitFilter(f); L.oidnExecuteFilter(f); m = C.c_char_p(); e = L.oidnGetDeviceError(dev, C.byref(m)); assert not e, m.value; return out
r = np.random.default_rng(1); yy, xx = np.mgrid[0:H, 0:W]; bg = np.stack([.30+.1*np.sin(xx/60), .24+.05*np.cos(yy/40), .18+0*xx], -1).astype(np.float32); SPP = 16
segs = [(r.uniform(20, W-20), r.uniform(20, H-20), r.uniform(0, 6.28), r.uniform(6, 16)) for _ in range(120)]
def render(width, rad, spp=SPP):
    im = np.zeros((H, W, 3), np.float32); alb = np.zeros_like(im); cov = np.zeros((H, W), np.float32)
    for s in range(spp):
        X, Y = xx+r.random((H, W)), yy+r.random((H, W)); hit = np.zeros((H, W), bool)
        for x, y, a, l in segs: u = (X-x)*np.cos(a)+(Y-y)*np.sin(a); v = -(X-x)*np.sin(a)+(Y-y)*np.cos(a); hit |= (np.abs(u) < l/2) & (np.abs(v) < width/2)
        c = np.where(hit[..., None], np.array([rad, rad*.6, rad*.25], np.float32), bg*(1+.35*r.normal(size=(H, W, 1)))); im += c; alb += np.where(hit[..., None], 0., .5); cov += hit
    return (im/spp).astype(np.float32), (alb/spp).astype(np.float32), cov/spp
for width, rad in ((.45, 460), (.45, 60), (.45, 12), (1.0, 60), (1.0, 12)):
    im, alb, cov = render(width, rad); d = den(im.copy(), alb.copy(), np.zeros_like(im)); m = cov > 0; print(f'width {width} px radiance {rad}: before {(im[m]-bg[m]).sum():9.0f} after {(d[m]-bg[m]).sum():9.0f} kept {(d[m]-bg[m]).sum()/(im[m]-bg[m]).sum():.2f} peak {im.max():.0f}->{d.max():.0f}')
    if width == .45 and rad == 460: cv2.imwrite('/tmp/refs03/c.png', (np.clip(np.hstack([im, d])/(1+np.hstack([im, d])*.6), 0, 1)**.45*255).astype(np.uint8)[..., ::-1])
