import sys,glob,os
from PIL import Image, ImageChops
d,out=sys.argv[1],sys.argv[2]
ims=[Image.open(f).convert("RGB") for f in sorted(glob.glob(f"{d}/*.png"))]
last=len(ims)-1
while last>0 and ImageChops.difference(ims[last],ims[last-1]).getbbox() is None: last-=1
ims=ims[:last+1]
sel=[ims[-1],ims[0],ims[30],ims[52],ims[95]]
m=Image.new("RGB",(1280,640*len(sel)))
for i,x in enumerate(sel): m.paste(x,(0,640*i))
pq=m.quantize(colors=240,method=Image.MEDIANCUT,dither=Image.Dither.NONE)
pl=pq.getpalette()[:240*3]
for h in ["e8a400","a26b00","fff3d6","c8412f","21804a","2ec46b","ff5f56","ffbd2e","27c93f","0866ff","ff6b35","e0603f","e4f4ea","fde7e2","eaf1fe"]:
    pl+= [int(h[i:i+2],16) for i in (0,2,4)]
pl+=[0,0,0]*(256-len(pl)//3)
pal=Image.new("P",(1,1));pal.putpalette(pl)
q=[im.quantize(palette=pal,dither=Image.Dither.NONE) for im in ims]
dur=[100]*len(q);dur[-1]=1500
q[0].save(out,save_all=True,append_images=q[1:],duration=dur,loop=0,optimize=True)
print(out,len(q),os.path.getsize(out),"seconds",sum(dur)/1000)
