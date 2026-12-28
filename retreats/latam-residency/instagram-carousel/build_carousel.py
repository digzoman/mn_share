"""LATAM Instagram carousel | 1080×1350 | editable layout/source.
Run with Python 3 + Pillow. Source images are the published residency page assets;
place exact files in photos/ (missing files are fetched automatically). Typography files are Google
Fonts Cormorant Garamond, DM Sans and DM Mono; set FONT_ROOT if necessary.
"""
from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path
import os, sys, subprocess
HERE=Path(__file__).resolve().parent
PHOTO=HERE/'photos'; OUT=HERE/'slides'; OUT.mkdir(exist_ok=True)
FONTS=Path(os.environ.get('FONT_ROOT','/usr/share/fonts/truetype/artifacts'))
W,H=1080,1350
FOREST='#192b22'; INK='#17291f'; CREAM='#f7f4ed'; PAPER='#fffdf8'; GOLD='#d1a970'; PALE='#e0c49a'; SAGE='#dce4d5'; TERRA='#a45c44'; MUTED='#5d6c61'; WHITE='#ffffff'; LINE='#c6d0bd'
URL='https://digzoman.github.io/mn_share/retreats/latam-residency/'
photos={'hero':'32064991','journal':'7083925','gym':'4944977','friends':'5935260','tulum':'4809115','medellin':'39068368','bogota':'19676274','santiago':'35858884','villa':'20512825','bed':'32956271','food':'6066052'}
def image_path(k):
    if k in photos:
        id=photos[k]; name=f'pexels-photo-{id}.jpeg'; width=1000 if k in {'villa','bed','food'} else 1200; url=f'https://images.pexels.com/photos/{id}/{name}?auto=compress&cs=tinysrgb&w={width}&fm=jpg'
    else:
        name={'host':'muneer-host-photo.webp','book':'the-abundant-boss-cover.webp'}[k];url=URL+'assets/'+name
    p=PHOTO/name
    if not p.exists():
        PHOTO.mkdir(exist_ok=True)
        subprocess.run(['curl','-fLs','-A','Mozilla/5.0',url,'-o',str(p)],check=True)
    return p
def font(kind,size):
    p={'serif':'cormorant-garamond/CormorantGaramond_700Bold.ttf','italic':'cormorant-garamond/CormorantGaramond_400Regular_Italic.ttf','sans':'dm-sans/DMSans_400Regular.ttf','bold':'dm-sans/DMSans_700Bold.ttf','mono':'dm-mono/DMMono_400Regular.ttf'}[kind]
    return ImageFont.truetype(str(FONTS/p),size)
def canvas(bg):
    a=Image.new('RGB',(W,H),bg);return a,ImageDraw.Draw(a)
def T(d,x,y,s,size=40,c=INK,k='sans',anchor='lt',maxw=None):
    f=font(k,size)
    if maxw is not None:
        while d.textlength(s,font=f)>maxw and size>18:
            size-=1;f=font(k,size)
    d.text((x,y),s,font=f,fill=c,anchor=anchor)
    return size
def lines(d,x,y,ss,size=42,c=INK,k='sans',step=None,maxw=None):
    step=step or int(size*1.16)
    for s in ss: T(d,x,y,s,size,c,k,maxw=maxw);y+=step
    return y
def photo(a,k,box,cent=(.5,.5)):
    x,y,w,h=box
    im=Image.open(image_path(k)).convert('RGB');im=ImageOps.fit(im,(w,h),method=Image.Resampling.LANCZOS,centering=cent)
    a.paste(im,(x,y))
def rect(d,x,y,w,h,c):d.rectangle((x,y,x+w-1,y+h-1),fill=c)
def rule(d,y,c=GOLD,x1=76,x2=1004):d.line((x1,y,x2,y),fill=c,width=2)
def header(d,n,dark=False):
    c=PALE if dark else TERRA
    T(d,76,67,'ALIGNED ABUNDANCE',27,c,'mono')
    T(d,1004,67,f'LATAM / 2027   {n:02d}/08',24,c,'mono','rt')
def foot(d,n,dark=False,note=''):
    c=PALE if dark else MUTED
    rule(d,1266,c)
    if note:T(d,76,1283,note,23,c,'sans',maxw=790)
    T(d,1004,1283,f'{n:02d}  /  08',23,c,'mono','rt')
def heading(d,y,a,b=None,dark=False):
    T(d,76,y,a,100,CREAM if dark else INK,'serif',maxw=928)
    if b:T(d,76,y+99,b,99,PALE if dark else TERRA,'italic',maxw=928)
def save(a,n,slug):
    a.save(OUT/f'{n:02d}-{slug}.jpg',quality=92,optimize=True,subsampling=0,progressive=True)
# 1. Personal, invitation-first cover. Site stock photo is explicitly illustrative.
a,d=canvas(FOREST);header(d,1,True)
T(d,76,149,'WHO’S COMING WITH ME TO',30,PALE,'mono')
T(d,68,207,'Latin America?',128,CREAM,'serif',maxw=948)
T(d,76,335,'A different way to live in 2027.',44,PALE,'italic',maxw=928)
photo(a,'hero',(0,422,1080,542),(.5,.65));rect(d,0,964,1080,386,FOREST)
T(d,76,1008,'LATAM ALIGNED ABUNDANCE',31,PALE,'mono')
T(d,76,1064,'Residency',94,CREAM,'serif')
T(d,76,1182,'JAN–MAR 2027  •  PLANNED',29,PALE,'bold')
T(d,1004,1182,'SWIPE  →',29,PALE,'bold','rt')
foot(d,1,True,'Illustrative photo • Not residency participants');save(a,1,'hook')
# 2. Who and why, using the existing villa illustration
a,d=canvas(CREAM);header(d,2)
heading(d,141,'Not a retreat.','A way to live.')
T(d,76,363,'A shared home. Inspiring people.',42,INK,'bold')
T(d,76,418,'Space to work, explore and grow.',42,INK,'sans')
photo(a,'villa',(76,500,928,385),(.5,.46))
rect(d,76,870,928,18,GOLD)
lines(d,76,923,['For growth-minded adults who want','healthier habits, meaningful connections','and time for their own priorities.'],41,INK,step=51,maxw=928)
T(d,76,1104,'Come solo, with a friend or with your partner.',33,TERRA,'bold',maxw=928)
T(d,76,1164,'One week or longer. Small groups.',32,MUTED,'sans')
foot(d,2,False,'Illustrative property • No accommodation booked');save(a,2,'who')
# 3. Three pillars rows
a,d=canvas(SAGE);header(d,3)
heading(d,143,'Three pillars.','One intention.')
rows=[('01','Cultivate abundance','Goals, meditation, gratitude','and inspired action.','journal'),('02','Strengthen your body','Optional movement, workouts','and healthy living.','gym'),('03','Connect deeply','Confidence, communication','and a meaningful social circle.','friends')]
for i,(n,title,l1,l2,k) in enumerate(rows):
    y=391+i*270
    rect(d,76,y,928,236,PAPER);photo(a,k,(76,y,300,236),(.5,.5))
    T(d,409,y+24,n,26,TERRA,'mono');T(d,409,y+65,title,56,INK,'serif',maxw=560)
    lines(d,409,y+133,[l1,l2],31,MUTED,step=37,maxw=560)
foot(d,3,False,'Illustrative photos • Optional participation');save(a,3,'pillars')
# 4. Destinations as a 2x2 editorial itinerary
a,d=canvas(CREAM);header(d,4)
heading(d,143,'Four destinations.','One intention.')
T(d,76,360,'JANUARY–MARCH 2027  /  PROPOSED ROUTE',27,TERRA,'mono',maxw=928)
cards=[('tulum','Tulum','MEXICO / JANUARY'),('medellin','Medellín','COLOMBIA / FEBRUARY'),('bogota','Bogotá','COLOMBIA / FEBRUARY'),('santiago','Santiago','CHILE / MARCH')]
for i,(k,name,when) in enumerate(cards):
    x=76+(i%2)*477;y=428+(i//2)*369
    rect(d,x,y,451,349,PAPER);photo(a,k,(x,y,451,225),(.5,.5))
    T(d,x+20,y+244,name,58,INK,'serif',maxw=418)
    T(d,x+20,y+310,when,22,TERRA,'mono',maxw=418)
T(d,76,1191,'Exact dates depend on group interest.',33,MUTED,'bold',maxw=928)
foot(d,4,False,'Planned destinations • Not confirmed dates');save(a,4,'destinations')
# 5. Typical flexible day
a,d=canvas(SAGE);header(d,5)
heading(d,143,'Structure','with freedom.')
T(d,76,365,'A typical day, at your own pace.',41,INK,'sans')
items=[('01','Morning','Optional yoga, movement & meditation'),('02','Late morning','Planned self-serve brunch'),('03','Daytime','Your work, projects, training or exploration'),('04','Dinner','Healthy shared dinner on most evenings (planned)'),('05','Selected evenings','Optional one-hour workshop, then your time')]
for i,(n,title,desc) in enumerate(items):
    y=465+i*144
    rect(d,76,y,928,126,PAPER)
    T(d,97,y+28,n,32,TERRA,'mono')
    T(d,183,y+16,title,47,INK,'serif')
    T(d,184,y+72,desc,31,MUTED,'sans',maxw=793)
T(d,76,1203,'All sessions are voluntary.',30,TERRA,'bold')
foot(d,5,False,'Example rhythm • Meals and arrangements are planned');save(a,5,'day')
# 6. Cost and planned inclusions
a,d=canvas(FOREST);header(d,6,True)
T(d,76,146,'SHARED LIVING, SHARED COSTS',27,PALE,'mono')
T(d,66,196,'$600',170,PALE,'serif')
T(d,76,378,'Estimated per person, per week',44,CREAM,'bold',maxw=928)
T(d,76,435,'Currency and final price to be confirmed.',34,PALE,'sans',maxw=928)
rule(d,500,PALE)
T(d,76,545,'Included in the plan',61,CREAM,'serif',maxw=928)
lines(d,76,628,['• Private bedroom in shared accommodation','• Planned brunch & shared dinners most evenings','• Optional wellness, social activities & workshops'],34,CREAM,step=51,maxw=928)
photo(a,'bed',(76,810,451,220),(.5,.48));photo(a,'food',(553,810,451,220),(.5,.5))
T(d,76,1060,'Arrange separately:',32,PALE,'bold')
lines(d,76,1111,['Flights, transport, insurance, personal purchases,','optional outings and meals out.'],31,CREAM,step=42,maxw=928)
foot(d,6,True,'Planning estimate • Property and meal coverage TBD');save(a,6,'cost')
# 7. Host credibility: real portrait and published book only
a,d=canvas(CREAM);header(d,7)
T(d,76,148,'MEET YOUR HOST',29,TERRA,'mono')
T(d,76,206,'Muneer Nawab.',111,INK,'serif',maxw=928)
photo(a,'host',(76,355,498,746),(.5,.40))
rect(d,596,355,408,746,SAGE)
T(d,621,384,'Entrepreneur.',52,INK,'serif',maxw=355)
T(d,621,450,'Author.',52,INK,'serif')
T(d,621,516,'World traveller.',52,INK,'serif',maxw=355)
lines(d,621,603,['A lifelong student of','abundance, personal','development and','meaningful connection.'],32,INK,step=39,maxw=355)
book=Image.open(image_path('book')).convert('RGB');book.thumbnail((151,246),Image.Resampling.LANCZOS)
a.paste(book,(621,827));lines(d,789,836,['THE','ABUNDANT','BOSS'],25,TERRA,'mono',step=32,maxw=184)
T(d,76,1143,'An invitation to explore new possibilities.',42,TERRA,'italic',maxw=928)
foot(d,7,False,'Host and book imagery from the residency website');save(a,7,'host')
# 8. Pure CTA on dark brand background, illustrated photo as a narrow scenic banner.
a,d=canvas(FOREST);header(d,8,True)
photo(a,'tulum',(0,137,1080,350),(.5,.52))
rect(d,0,487,1080,863,FOREST)
T(d,76,542,'READY TO EXPLORE?',28,PALE,'mono')
T(d,76,596,'Pick your path.',115,CREAM,'serif',maxw=928)
lines(d,76,751,['Single or in a relationship?','Choose the experience that fits you.'],43,CREAM,'sans',step=52,maxw=928)
rect(d,76,906,928,112,PALE)
T(d,540,942,'EXPRESS YOUR INTEREST  →',35,FOREST,'bold','mt')
T(d,76,1050,'ampgrowth.com/retreats/latam-residency/',39,CREAM,'bold',maxw=928)
lines(d,76,1140,['A short survey, not a booking or payment.','Final plans will be agreed separately.'],32,PALE,'sans',step=43,maxw=928)
foot(d,8,True,'Concept and interest collection only');save(a,8,'cta')
