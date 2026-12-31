import sys
OUT=sys.argv[1] if len(sys.argv)>1 else 'cars'
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
R=__import__('os').getcwd()+'/'  # run from the repo root
f=TTFont(R+'fonts/unbounded.woff2'); f=instantiateVariableFont(f,{'wght':600}); f.flavor=None; f.save('/tmp/unb.ttf')
W,H=1200,630
im=Image.new('RGB',(W,H),'white')
g=Image.new('L',(W,H),0); ImageDraw.Draw(g).ellipse((250,-120,950,580),fill=36); g=g.filter(ImageFilter.GaussianBlur(120))
im.paste(Image.new('RGB',(W,H),'#ff335f'),(0,0),g)
d=ImageDraw.Draw(im)
F=lambda s:ImageFont.truetype('/tmp/unb.ttf',s)
d.text((60,52),'Eugene K.',font=F(26),fill='#111'); x=60+d.textlength('Eugene K.',font=F(26)); d.ellipse((x+8,68,x+20,80),fill='#ff335f')
big=F(58)
d.text((60,112),'3D car films and',font=big,fill='#111')
d.text((60,184),'renders for ',font=big,fill='#111'); x=60+d.textlength('renders for ',font=big); d.text((x,184),'auto brands',font=big,fill='#ff335f')
def tile(p,x,y,w):
    h=round(w*9/16); t=ImageOps.fit(Image.open(p).convert('RGB'),(w,h),Image.LANCZOS)
    m=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w*2-1,h*2-1),36,fill=255); im.paste(t,(x,y),m.resize((w,h),Image.LANCZOS))
c=R+OUT+'/'
tile(c+'stills/colors-1600.webp',60,298,528)
tile(c+'stills/wheel-1600.webp',612,298,528)
im.save(R+OUT+'/og.jpg',quality=88,optimize=True)
