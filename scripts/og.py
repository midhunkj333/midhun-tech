# Social sharing image (needs Pillow; only to regenerate).
from PIL import Image, ImageDraw, ImageFont
im=Image.new('RGB',(1200,630),'#080d19'); d=ImageDraw.Draw(im)
for x in range(0,1200,60): d.line([(x,0),(x,630)],fill='#101a2c')
for y in range(0,630,60): d.line([(0,y),(1200,y)],fill='#101a2c')
pts=[(860,120),(1040,90),(1110,260),(1000,420),(840,330),(920,230)]
for a,b in zip(pts,pts[1:]+pts[:1]): d.line([a,b],fill='#2b5aa8',width=2)
for x,y in pts: d.ellipse([x-9,y-9,x+9,y+9],fill='#080d19',outline='#22d3ee',width=3)
F='/usr/share/fonts/opentype/inter/Inter-%s.otf'
f=lambda w,s:ImageFont.truetype(F%w,s)
d.text((80,210),'midhun',font=f('Bold',96),fill='#f8fafc')
d.text((80+d.textlength('midhun',font=f('Bold',96)),210),'.tech',font=f('Bold',96),fill='#22d3ee')
d.text((84,345),'Ideas. Technology. Possibilities.',font=f('Regular',40),fill='#94a3b8')
d.text((84,500),'Founded by Midhun K Jayan',font=f('SemiBold',28),fill='#f8fafc')
im.save('public/assets/images/og-default.png',optimize=True)
