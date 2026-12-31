import cv2,json,numpy as np,subprocess,sys
a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; one=len(sys.argv)>4
cv2.setNumThreads(1); P='../proj3/'; SRC=sys.argv[4] if one else P+'assets/footage/A2.mp4'
K=json.load(open('a2.json')); N=len(K); M=json.load(open(P+'edit/cutmap.json'))['A2']['map']
last=None
for i in range(N):
    if K[i] is None: K[i]=last or next(k for k in K if k)
    last=K[i]
A=np.array(K,float)[:,:,:2]; top,chin,l,r=A[:,0],A[:,1],A[:,2],A[:,3]
ax=top-chin; ang=np.arctan2(ax[:,0],-ax[:,1])*.6+np.arctan2((r-l)[:,1],(r-l)[:,0])*.4; hgt=np.hypot(*ax.T)
cx=(l[:,0]+r[:,0])/2*.45+top[:,0]*.55; D=np.stack([cx,top[:,1],ang,hgt],1)
cuts=[0]+[round(m[2]*30) for m in M[1:]]+[N]; size=np.zeros(N)
def sm(x,s):
    k=np.exp(-np.arange(-3*s,3*s+1)**2/(2*s*s));k/=k.sum();p=min(3*s,len(x)-1); 
    return np.convolve(np.pad(x,3*s,'edge'),k,'valid')
for u,v in zip(cuts,cuts[1:]):
    if v-u<2: continue
    for j,s in ((0,2),(1,2),(2,4),(3,12)):
        q=D[u:v,j].copy(); w=np.array([np.median(q[max(0,i-3):i+4]) for i in range(len(q))]); D[u:v,j]=sm(w,s)
D[:,3]=np.median(D[:,3])*.5+D[:,3]*.5
L=np.stack([sm(D[:,0],30),sm(D[:,1],30)],1)
H=[cv2.imread(f'hat{i}.png',-1).astype('f4') for i in range(3)]
for h in H: h[...,:3]*=h[...,3:]/255
rs=np.random.RandomState(4)
def cloud(w,h):
    n=np.zeros((h,w),'f4')
    for o,am in ((3,1),(6,.6),(12,.35)): 
        z=rs.rand(o,o*3).astype('f4'); z[:,-1]=z[:,0]; n+=cv2.resize(z,(w,h),interpolation=cv2.INTER_CUBIC)*am
    n-=n.min(); return n/n.max()
F1,F2=cloud(1440,270),cloud(1440,270)
yy,xx=np.mgrid[0:270,0:480].astype('f4')*4
OFF=round(next(m[2] for m in M if m[0]>115)*30)   # "I am Aiman": the hat goes, the room lights up
x=np.arange(256)/255.; curve=np.clip((x**1.18)*1.0,0,1)
def frame(f,n):
    q=np.clip((n-OFF)/24,0,1); amt=1-.75*q
    g=f.astype('f4')/255; Y=g@np.array([.114,.587,.299],'f4'); d=Y[...,None]*.5+g*.5
    tint=np.array([1.10,1.0,.90],'f4'); warm=np.array([.82,1.0,1.13],'f4')
    cxx,cyy=L[n,0],L[n,1]+130; s=np.exp(-(((xx-cxx)/520)**2+((yy-cyy)/430)**2)**1.1); s*=1+.035*np.sin(n*.37)+.025*np.sin(n*.91+1)
    s=cv2.resize(s,(1920,1080),interpolation=cv2.INTER_LINEAR)[...,None]
    o=d**1.12*(tint*(1-s)+warm*s)*(.24+.88*s)
    u=int(n*.7)%960; v=int(n*1.1)%960; fog=F1[:,u:u+480]*F2[:,960-v:1440-v]*(.25+.75*yy/1080)
    fog=cv2.resize(fog,(1920,1080),interpolation=cv2.INTER_LINEAR)[...,None]*.20; o=o+fog*(1-o)*np.array([1.05,1,.92],'f4')
    o=np.clip(o*amt+g*(1-amt),0,1)*255
    p=np.clip((n-OFF)/14,0,1)
    if p<1:
        h=H[(n//5)%3]; X,Y0,an,hh=D[n]; k=hh*1.92/840*(1+.0*p); an=an+p*.9; up=-p*p*520
        c,s_=np.cos(an)*k,np.sin(an)*k; ax_,ay=420,492
        T=np.array([[c,-s_,X-c*ax_+s_*ay+p*120],[s_,c,Y0+hh*.02-s_*ax_-c*ay+up]])
        w=cv2.warpAffine(h,T,(1920,1080),flags=cv2.INTER_AREA if k<.5 else cv2.INTER_LINEAR); al=w[...,3:]/255; lit=.80
        o=o*(1-al*.999)+w[...,:3]*lit
    return np.clip(o,0,255).astype('u1')
c=cv2.VideoCapture(SRC); c.set(cv2.CAP_PROP_POS_FRAMES,a)
if one=='':pass
if not out.endswith('.mp4'):
    ns=[int(v) for v in out.split(',')]; im=[]
    for n in ns: c.set(cv2.CAP_PROP_POS_FRAMES,n); im.append(cv2.resize(frame(c.read()[1],n),(960,540),interpolation=cv2.INTER_AREA))
    cv2.imwrite('bk.jpg',np.vstack([np.hstack(im[i:i+3]) for i in range(0,len(im),3)])); sys.exit()
e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-crf','15','-preset','veryfast','-g','30','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
for n in range(a,b):
    ok,f=c.read()
    if not ok: break
    e.stdin.write(frame(f,n).tobytes())
e.stdin.close(); print(n,e.wait())
