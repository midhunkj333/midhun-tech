from fontTools import subset
from fontTools.ttLib import TTFont
src='/usr/share/fonts/opentype/inter/Inter-%s.otf'
for w,n in (('Regular',400),('SemiBold',600)):
    f=TTFont(src%w)
    o=subset.Options(); o.layout_features=['kern','liga','tnum','calt']; o.name_IDs=['*']
    s=subset.Subsetter(o)
    s.populate(unicodes=list(range(0x20,0x7f))+list(range(0xa0,0x180))+[0x2013,0x2014,0x2018,0x2019,0x201c,0x201d,0x2022,0x2026,0x20ac,0x20b9,0x2122,0x2190,0x2192,0x2197,0x2212,0x2713])
    s.subset(f); f.flavor='woff'; f.save(f'public/assets/fonts/inter-{n}.woff')
