from PIL import Image,ImageDraw,ImageFilter
import numpy as np,random,sys
INK=(43,27,20,255)
def bez(P,n=60):
    P=np.array(P,float);t=np.linspace(0,1,n)[:,None];out=[]
    for k in range(0,len(P)-1,3):
        a,b,c,d=P[k:k+4];out.append((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d)
    return np.vstack(out)
def hat(seed,k=3):
    """deerstalker, 420x300, sketch style; anchor = middle of the brim (210,235)"""
    r=np.random.RandomState(seed);W,H=420*k,300*k
    def wob(q,a=1.6):
        n=len(q);f=np.zeros_like(q)
        for _ in range(3):
            w=r.uniform(1,5);f+=np.stack([np.sin(np.linspace(0,w*6.28,n)+r.uniform(0,6.28)),np.sin(np.linspace(0,w*6.28,n)+r.uniform(0,6.28))],1)*a/2
        return (q+f)*k
    im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
    def shape(P,fill,plaid=True,lw=5):
        q=bez(P);m=Image.new('L',(W,H));ImageDraw.Draw(m).polygon([tuple(p) for p in wob(q,.5)],fill=255)
        t=Image.new('RGBA',(W,H),fill);td=ImageDraw.Draw(t)
        if plaid:
            for i,x in enumerate(range(-300,760,30)):
                td.line([(x*k,0),((x+40)*k,H)],fill=(92,58,38,255) if i%2 else (214,160,74,255),width=(5 if i%2 else 2)*k)
            for i,y in enumerate(range(0,300,28)):
                td.line([(0,y*k),(W,(y+6)*k)],fill=(92,58,38,255) if i%2 else (214,160,74,255),width=(5 if i%2 else 2)*k)
            t=Image.blend(t,Image.new('RGBA',(W,H),fill),.45)
        sh=np.asarray(t).copy().astype('f4');yy=np.linspace(1.12,.78,H)[:,None,None];xx=np.linspace(1.08,.86,W)[None,:,None];sh[...,:3]=np.clip(sh[...,:3]*yy*xx,0,255);t=Image.fromarray(sh.astype('u1'))
        im.paste(t,(0,0),m)
        for w,a in ((lw,255),(2,255)): d.line([tuple(p) for p in wob(q,1.7)],fill=INK[:3]+(a,),width=w*k,joint='curve')
    B=(158,112,70,255)
    shape([(8,232),(0,205),(40,186),(110,190),(150,192),(150,240),(120,246),(80,252),(20,258),(8,232)],(134,92,56,255))   # back peak
    shape([(412,232),(420,205),(380,186),(310,190),(270,192),(270,240),(300,246),(340,252),(400,258),(412,232)],(134,92,56,255))
    shape([(62,226),(48,90),(110,24),(210,24),(310,24),(372,90),(358,226),(310,244),(110,244),(62,226)],B)   # crown
    q=bez([(210,26),(196,80),(196,170),(208,240)]);d.line([tuple(p) for p in wob(q)],fill=INK,width=3*k)
    shape([(70,196),(60,120),(100,64),(196,40),(204,70),(190,120),(150,196),(130,214),(80,214),(70,196)],(172,124,78,255))   # flaps tied up
    shape([(350,196),(360,120),(320,64),(224,40),(216,70),(230,120),(270,196),(290,214),(340,214),(350,196)],(172,124,78,255))
    shape([(60,222),(110,196),(310,196),(360,222),(384,248),(330,262),(210,262),(90,262),(36,248),(60,222)],(120,80,48,255),True)   # front peak
    R=(74,44,30,255)
    for s in (-1,1): shape([(210,34),(210+s*20,2),(210+s*62,2),(210+s*56,34),(210+s*52,56),(210+s*20,50),(210,34)],R,False,4)
    d.ellipse([199*k,24*k,221*k,46*k],fill=R,outline=INK,width=3*k)
    return im.resize((840,600),Image.LANCZOS)
if __name__=='__main__':
    for s in range(3): hat(s).save(f'hat{s}.png')
    bg=Image.new('RGBA',(840,600),(200,195,180,255));bg.alpha_composite(hat(0));bg.save('hatv.png')
