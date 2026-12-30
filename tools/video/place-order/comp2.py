import json, os
from PIL import Image, ImageDraw
L='layers2/'; os.makedirs('out',exist_ok=True)
for f in os.listdir('out'): os.remove('out/'+f)
marks=json.load(open('timing.txt')); keys=['k1','k2','k3','k3','k4','k4','k5','k5','k5b','k6']
N=len(os.listdir('screen'))
bg=Image.open(L+'bg.png').convert('RGBA')
m=Image.new('L',(720,1280),0);ImageDraw.Draw(m).rounded_rectangle((0,0,719,1279),44,fill=255)
cache={}
def lay(n):
  if n not in cache: cache[n]=Image.open(L+n+'.png').convert('RGBA')
  return cache[n]
def keyat(i):
  k=None;start=0;prev=None
  for (f,_),kk in zip(marks,keys):
    if f<=i:
      if kk!=k: prev=k; start=f
      k=kk
  return k,start,prev
for i in range(N):
  k,start,prev=keyat(i); age=i-start
  c=bg.copy(); c.paste(Image.open(f'screen/{i:05d}.jpg').convert('RGBA'),(180,500),m)
  t=lay('title_'+k); fr=lay('front_'+k)
  if age<8 and k!=prev:
    s=0.7+0.3*(1-(1-age/8)**3)+ (0.06*(1-abs(age-6)/2) if 4<=age<8 else 0)
    bb=t.getbbox(); crop=t.crop(bb); w,h=crop.size
    cr=crop.resize((max(1,int(w*s)),max(1,int(h*s)))); cx=(bb[0]+bb[2])//2; cy=(bb[1]+bb[3])//2
    c.alpha_composite(cr,(cx-cr.width//2,cy-cr.height//2))
    a=fr.copy(); a.putalpha(a.getchannel('A').point(lambda v:int(v*min(1,age/6)))); c.alpha_composite(a)
  else:
    c.alpha_composite(t); c.alpha_composite(fr)
  c.convert('RGB').save(f'out/{i:05d}.jpg',quality=92)
print('done',N)
