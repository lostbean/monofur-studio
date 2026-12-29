from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.designspaceLib import *
from fontTools import varLib
from fontTools.otlLib.builder import buildStatTable
from math import *
from fontTools.ttLib import newTable
from fontTools.ttLib.tables.ttProgram import Program
import unicodedata as ud,os,subprocess,sys
weights={200:'ExtraLight',300:'Light',400:'Regular',500:'Medium',600:'SemiBold',700:'Bold'}
fam='Monofur Studio'
def poly(*pts,rev=False):
 if sum(x*v-y*u for (x,y),(u,v) in zip(pts,pts[1:]+pts[:1]))>0:pts=pts[::-1]
 if rev:pts=pts[::-1]
 pen.moveTo(pts[0])
 for pt in pts[1:]:pen.lineTo(pt)
 pen.closePath()
def rect(a,b,c,d,rev=False):poly((a,b),(a,d),(c,d),(c,b),rev=rev)
def dot(x,y,r,rev=False):
 q=.41421356*r;s=-1 if rev else 1
 pen.moveTo((x+r,y));pen.qCurveTo(*[(x+a,y+s*b) for a,b in [(r,-q),(q,-r),(-q,-r),(-r,-q),(-r,q),(-q,r),(q,r),(r,q),(r,0)]]);pen.closePath()
def line(x,y,u,v,w=None):
 w=w or stroke;a=complex(u-x,v-y);b=a*1j/abs(a)*w/2;h,k=b.real,b.imag
 poly((x+h,y+k),(u+h,v+k),(u-h,v-k),(x-h,y-k))
def path(*pts,w=None):
 for a,b in zip(pts,pts[1:]):line(*a,*b,w)
 for a in dict.fromkeys(pts):dot(*a,(w or stroke)/2)
def start():
 global pen
 pen=TTGlyphPen(None)
def put(ch,width=1200):
 n=ch if len(ch)>1 else cm.setdefault(ord(ch),'uni%04X'%ord(ch))
 g=pen.glyph();gly[n]=g;g.recalcBounds(gly);f['hmtx'][n]=(width,g.xMin);return n
def copy(ch,x=0,y=0,s=1,t=1):
 gly[cm[ord(ch)]].draw(TransformPen(pen,(s,0,0,t,x,y)),gly)
def box(i):
 desc=ud.name(chr(i))[13:];start()
 if 'DASH' in desc:
  num={'DOUBLE':2,'TRIPLE':3,'QUADRUPLE':4}[desc.split()[1]];v='VERTICAL' in desc;l=(2400 if v else 1200)/num;r=150 if 'HEAVY' in desc else 75
  for j in range(num):
   a=(j+.13)*l;b=(j+.87)*l
   if v:rect(600-r,a-450,600+r,b-450)
   else:rect(a,750-r,b,750+r)
 elif 'DIAGONAL' in desc:
  if 'UPPER RIGHT' in desc or 'CROSS' in desc:poly((0,-450),(84,-450),(1200,1782),(1200,1950),(1116,1950),(0,-282))
  if 'UPPER LEFT' in desc or 'CROSS' in desc:poly((0,1950),(84,1950),(1200,-282),(1200,-450),(1116,-450),(0,1782))
 elif 'ARC' in desc:
  a=1 if 'RIGHT' in desc else -1;b=1 if 'UP' in desc else -1
  def pt(x,y):return (600+a*x,750+b*y)
  pen.moveTo(pt(600,75));pen.lineTo(pt(380,75));pen.qCurveTo(pt(75,75),pt(75,380));pen.lineTo(pt(75,1200));pen.lineTo(pt(-75,1200));pen.lineTo(pt(-75,380));pen.qCurveTo(pt(-75,-75),pt(380,-75));pen.lineTo(pt(600,-75));pen.closePath()
 else:
  for part in desc.split(' AND '):
   r=150 if 'HEAVY' in part or ('LIGHT' not in part and desc.startswith('HEAVY')) else 75
   if 'LEFT' in part or 'HORIZONTAL' in part:rect(0,750-r,600+r,750+r)
   if 'RIGHT' in part or 'HORIZONTAL' in part:rect(600-r,750-r,1200,750+r)
   if 'UP' in part or 'VERTICAL' in part:rect(600-r,750-r,600+r,1950)
   if 'DOWN' in part or 'VERTICAL' in part:rect(600-r,-450,600+r,750+r)
 put(chr(i))
def icons():
 for i in range(0x2500,0x2580):
  if i not in cm:box(i)
 for i in range(0x2580,0x25a0):
  if i in cm:continue
  start()
  if i<=0x2588:rect(0,-450,1200,-450+300*(i-0x2580))
  elif i<=0x258f:rect(0,-450,150*(0x2590-i),1950)
  elif i==0x2594:rect(0,1650,1200,1950)
  elif i in [0x2599,0x259b,0x259c,0x259f]:
   sx=1 if i in [0x2599,0x259b] else -1
   sy=1 if i in [0x2599,0x259f] else -1
   poly(*[(600+x*sx,750+y*sy) for x,y in [(-600,-1200),(-600,1200),(0,1200),(0,0),(600,0),(600,-1200)]])
  elif i==0x2595:rect(1050,-450,1200,1950)
  else:
   for j in [ '3','4','1','134','14','123','124','2','23','234'][i-0x2596]:
    x=600 if j in '24' else 0;y=750 if j in '12' else -450;rect(x,y,x+600,y+1200)
  put(chr(i))
 for ch in '•◦○●▪▫□■▬▲►▼◄◊◘◙☺☻♠♣♥♦♪♫‾✓✗☐☑☒→←↑↓↔↕⇒−–—_…':
  start();w=stroke*.72
  if ch in '•◦○●':
   r=(238 if ch in '•◦' else 454)+delta*.7;dot(600,525,r)
   if ch in '◦○':dot(600,525,r-min(w,r*.51),True)
  elif ch in '▪▫□■☐☑☒':
   r=225+delta*.65 if ch in '▪▫' else 510
   rect(600-r,525-r,600+r,525+r)
   if ch in '▫□☐☑☒':rect(600-r+w,525-r+w,600+r-w,525+r-w,True)
   if ch=='☑':path((350,515),(522,318),(852,764),w=w)
   if ch=='☒':
    for s in [-1,1]:path((380,525+s*220),(820,525-s*220),w=w)
  elif ch=='✓':path((152,562),(470,167),(1040,1030))
  elif ch=='✗':
   for s in [-1,1]:path((236,525+s*394),(964,525-s*394))
  elif ch=='▬':rect(84,310,1116,740)
  elif ch in '▲►▼◄':
   a=1j**('▲◄▼►'.index(ch));poly(*[(600+(a*z).real,525+(a*z).imag) for z in [490j,490-340j,-490-340j]])
  elif ch in '◊♦':
   for r in ([468,468-w*1.25] if ch=='◊' else [468]):poly((600-r,550),(600,550+r*1.35),(600+r,550),(600,550-r*1.35),rev=r<468)
  elif ch in '◘◙':
   rect(60,-15,1140,1065);dot(600,525,265 if ch=='◘' else 410,True)
   if ch=='◙':dot(600,525,310)
  elif ch in '☺☻':
   dot(600,525,522)
   if ch=='☺':dot(600,525,440,True)
   for x in [430,770]:dot(x,652,60,ch=='☻')
   a=[(350,452),(600,116),(850,452),(792,495),(600,236),(408,495)]
   if ch=='☻':a=a[::-1]
   pen.moveTo(a[0]);pen.qCurveTo(*a[1:3]);pen.lineTo(a[3]);pen.qCurveTo(*a[4:]);pen.closePath()
  elif ch in '♠♥':
   def pt(x,y):return (x,y if ch=='♥' else 1240-y)
   pen.moveTo(pt(600,60));pen.qCurveTo(pt(54,534),pt(54,804));pen.qCurveTo(pt(54,1310),pt(600,952));pen.qCurveTo(pt(1146,1310),pt(1146,804));pen.qCurveTo(pt(1146,534),pt(600,60));pen.closePath()
   if ch=='♠':poly((600,770),(810,0),(390,0))
  elif ch=='♣':
   for p in [(600,902),(328,511),(872,511)]:dot(*p,277)
   poly((600,825),(810,0),(390,0))
  elif ch in '♫♪':
   for x in ([288,902] if ch=='♫' else [435]):dot(x,195,192);rect(x+87,195,x+192,1300)
   if ch=='♫':rect(375,1100,1094,1300)
   else:poly((522,1300),(1010,976),(1010,726),(522,1050))
  elif ch in '–—_‾−':
   y={'_':-172,'‾':1650}.get(ch,605);m={'–':155,'−':110}.get(ch,0);rect(m,y-stroke/2,1200-m,y+stroke/2)
  elif ch=='…':
   for x in [200,600,1000]:dot(x,112,110+delta*.68)
  else:
   v=ch in '↑↓↕'
   def pt(x,y):return (600-y,610+x) if v else (600+x,610+y)
   for h in ([-126,126] if ch=='⇒' else [0]):line(*pt(-440,h),*pt(420 if ch!='⇒' else 312,h),w)
   for s in ([-1,1] if ch in '↔↕' else [-1] if ch in '←↓' else [1]):path(pt(s*165,299),pt(s*473,0),pt(s*165,-299),w=w)
  put(ch)
 for i in range(4):
  start();a=0 if i<2 else 1200;b=1200-a
  if i%2:line(a,-450,b,750,96);line(b,750,a,1950,96)
  else:poly((a,-450),(b,750),(a,1950))
  put(chr(0xe0b0+i))
def features():
 marks={768:'`',769:'´',770:'ˆ',771:'˜',772:'ˉ',774:'˘',775:'˙',776:'¨',778:'˚',779:'˝',780:'ˇ',806:',',807:'¸',808:'˛',803:'.'}
 classes=[];rules=[];subs=[]
 for k,ch in marks.items():
  g=gly[cm[ord(ch)]];start();x=-round((g.xMin+g.xMax)/2);y=-g.yMin if k<800 else -g.yMax
  copy(ch,x,y);n=put(chr(k),0);classes.append('markClass %s <anchor 0 0> @%s;'%(n,'above' if k<800 else 'below'))
 for ch in 'ȘșȚț':
  start();copy(ud.normalize('NFD',ch)[0]);copy(',',0,-120,.77,.74);put(ch)
 for k,n in list(cm.items()):
  ch=chr(k)
  if not ud.category(ch).startswith('L') or k>=0xe000:continue
  g=gly[n];y=g.yMax+96;z=g.yMin-39;x=600+int(ital*(y-525)*.23)
  rules.append('pos base %s <anchor %d %d> mark @above <anchor %d %d> mark @below;'%(n,x,y,600-ital*140,z))
  seq=ud.normalize('NFD',ch)
  if len(seq)==2 and ord(seq[1]) in marks and ord(seq[0]) in cm:subs.append('sub %s %s by %s;'%(cm[ord(seq[0])],cm[ord(seq[1])],n))
 start();copy('0');pen.points=pen.points[:pen.endPts[1]+1];pen.types=pen.types[:len(pen.points)];pen.endPts=pen.endPts[:2];line(270-ital*96,163,930+ital*142,1112,stroke*.6);put('zero.slash')
 lig=[];defs=[]
 start();put('code.pad')
 for seq in ['===','!=','->','=>','<=','>=','|>']:
  start();w=stroke*.84
  if seq=='|>':
   path((630,88),(630,1142),(1770,615),(630,88),w=w)
  elif seq=='===':
   for y in [344,615,886]:rect(295,y-w/2,3305,y+w/2)
  elif seq=='!=':
   for y in [430,800]:rect(420,y-w/2,1980,y+w/2)
   path((850,80),(1550,1150),w=w)
  elif seq in ['<=','>=']:copy('≤' if seq=='<=' else '≥',300,0,1.5,1)
  else:
   for y in ([615] if seq=='->' else [470,760]):line(255,y,2040 if seq=='->' else 1845,y,w)
   path((1580,1040),(2120,615),(1580,190),w=w)
  idx=str(len(lig));n=put('code'+idx)
  parts=[]
  for j,ch in enumerate(seq):
   key='op'+idx+'p'+str(j);source=cm[ord(ch)];dest=n if not j else 'code.pad'
   defs.append('lookup '+key+' { sub '+source+' by '+dest+'; } '+key+';')
   parts.append(source+"' lookup "+key)
  lig.append('sub '+' '.join(parts)+';')
 for table in f['cmap'].tables:
  if table.isUnicode():table.cmap=cm.copy()
 fea='languagesystem DFLT dflt; languagesystem latn dflt; languagesystem grek dflt; languagesystem cyrl dflt;\n'+'\n'.join(classes+defs)
 for tag,rows in [('ccmp',subs),('mark',rules),('dlig',lig),('zero',['sub %s by zero.slash;'%cm[48]])]:fea+='\nfeature '+tag+' {\n'+'\n'.join(rows)+'\n} '+tag+';'
 order=f.getGlyphOrder()
 f.setGlyphOrder([order[0]]+sorted(order[1:],key=lambda n:f['hmtx'][n][0]))
 addOpenTypeFeaturesFromString(f,fea)
def make(wt):
 global f,cm,gly,delta,stroke,pen
 f=TTFont('monof5%d.ttf'%(5+ital));cm=f.getBestCmap().copy();gly=f['glyf'];delta=(wt-400)*(.155 if wt<=400 else .11);stroke=150+2*delta
 codes={v:k for k,v in cm.items()}
 if 'kern' in f:del f['kern']
 keepnames=set(cm.values())|{'.notdef','.null'}
 for tab in f['cmap'].tables:
  if tab.cmap.get(13)=='nonmarkingreturn':tab.cmap[13]='.null'
  if not tab.isUnicode():tab.cmap={k:v for k,v in tab.cmap.items() if v in keepnames}
 for n in set(f.getGlyphOrder())-keepnames:
  del f['hmtx'].metrics[n];del gly[n]
 f.setGlyphOrder(gly.glyphOrder)
 for n in list(f.getGlyphOrder()):
  g=gly[n];g.removeHinting();k=codes.get(n,0)
  if not g.numberOfContours or 0x2500<=k<=0x259f:continue
  if n in ('K','Kappa','Kcedilla','aogonek','afii10061','afii10028','AE','AEacute','female'):
   from fontTools.ttLib.tables._g_l_y_f import GlyphCoordinates
   keep=[];ends=[];startidx=0
   for last in g.endPtsOfContours:
    pts=g.coordinates[startidx:last+1]
    if max(max(v)-min(v) for v in zip(*pts))>=35:
     keep.extend(range(startidx,last+1));ends.append(len(keep)-1)
    startidx=last+1
   g.coordinates=GlyphCoordinates([g.coordinates[j] for j in keep]);g.flags=bytearray(g.flags[j] for j in keep)
   g.numberOfContours=len(ends);g.endPtsOfContours=ends
  coords=g.coordinates;begin=0;d=0 if n=='EuroFurence' else delta
  if chr(k) in '@&%‰#æÆǼǽœŒ⅛⅜⅝⅞':d*=.57
  if chr(k) in '.,:;!?‘’“”':d=d*.7+7
  for end in g.endPtsOfContours:
   pts=[complex(x,y) for x,y in coords[begin:end+1]]
   for j,p in enumerate(pts):
    a=p-pts[j-1];b=pts[(j+1)%len(pts)]-p
    if not a or not b:continue
    v=(a/abs(a)+b/abs(b))*1j
    shift=v*d*2/max(1.5,abs(v)**2)
    coords[begin+j]=(round(p.real+shift.real),round(p.imag+shift.imag))
   begin=end+1
  g.recalcBounds(gly);f['hmtx'][n]=(f['hmtx'][n][0],g.xMin)
 for t in ['hdmx','fpgm','prep','cvt ','PCLT']:
  if t in f:del f[t]
 if ital:
  roman=TTFont('monof55.ttf')
  for k,n in cm.items():
   if 0x2500<=k<=0x259f:
    g=roman['glyf'][roman.getBestCmap()[k]];g.removeHinting();gly[n]=g;f['hmtx'][n]=(1200,g.xMin)
 icons()
 start()
 # Narrow P with an independent counter, short t and open s.
 w=104+delta*.84
 base=pen
 pen=TransformPen(base,(1,0,.155*ital,1,-98*ital,0))
 path((118,68),(118,1420),w=w)
 pen.moveTo((118,1420+w/2));pen.qCurveTo((512+w/2,1420+w/2),(512+w/2,1060));pen.qCurveTo((512+w/2,700-w/2),(118,700-w/2));pen.lineTo((118,700+w/2));pen.qCurveTo((512-w/2,700+w/2),(512-w/2,1060));pen.qCurveTo((512-w/2,1420-w/2),(118,1420-w/2));pen.closePath()
 path((564,908),(564,180),(615,72),(702,72),w=w*.87)
 path((414,587),(708,587),w=w*.87)
 path((1090,548),(1030,597),(908,590),(843,514),(846,418),(1084,267),(1090,162),(1024,77),(903,72),(842,116),w=w*.83)
 pen=base
 put('₧')
 start()
 dot(600,643,325);dot(600,643,325-stroke*.67,True)
 for j in range(8):
  u=cos(j*pi/4);v=sin(j*pi/4)
  path((600+428*u,643+428*v),(600+531*u,643+531*v),w=stroke*.52)
 put('☼')
 # Align terminal symbols to the full typographic line.
 for n in {v for k,v in cm.items() if 0x2500<=k<=0x259f or 0xe0b0<=k<=0xe0b3}:
  g=gly[n]
  for j,(x,y) in enumerate(g.coordinates):
   g.coordinates[j]=(x,max(-680,min(2080,round(700+(y-750)*1.15))))
  g.recalcBounds(gly)
 features()
 os2=f['OS/2'];os2.usWeightClass=wt;os2.fsSelection=ital+(32 if wt==700 else 64 if not ital else 0);f['head'].macStyle=ital*2+int(wt==700)
 f['post'].italicAngle=-15 if ital else 0
 os2.panose.bProportion=9;os2.version=4;os2.sCapHeight=1500;os2.sxHeight=1050;os2.usDefaultChar=0;os2.usBreakChar=32;os2.usMaxContext=3;os2.ulCodePageRange1=1;os2.ulCodePageRange2=0;os2.recalcCodePageRanges(f);os2.fsSelection|=128;os2.usWinAscent=2300;os2.usWinDescent=680;os2.recalcUnicodeRanges(f)
 f['hhea'].ascent=os2.sTypoAscender=2080;f['hhea'].descent=os2.sTypoDescender=-680;f['hhea'].lineGap=0
 style=weights[wt];full=(style+' Italic' if wt!=400 else 'Italic') if ital else style
 legacy=fam+(' '+style if wt not in [400,700] else '')
 ps=fam.replace(' ','')+'-'+full.replace(' ','')
 name=f['name'];name.names=[x for x in name.names if x.nameID==0 and x.platformID==3]
 for i,s in {1:legacy,2:full if wt in [400,700] else ('Italic' if ital else 'Regular'),3:'3.004;LOCAL;'+ps,4:fam+' '+full,5:'Version 3.004',6:ps,16:fam,17:full}.items():name.setName(s,i,3,1,1033)
 f['head'].fontRevision=3.004;f['head'].flags|=8
 target='masters/'+ps+'.ttf';f.save(target);return target
def web(path):
 t=TTFont(path);t.flavor='woff2';t.save('kit/Web/'+os.path.basename(path)[:-4]+'.woff2')
for ital in [0,1]:
 doc=DesignSpaceDocument();axis=doc.newAxisDescriptor();axis.name='Weight';axis.tag='wght';axis.minimum=200;axis.maximum=700;axis.default=400;doc.addAxis(axis)
 for wt in weights:
  p=make(wt);print(p,flush=True)
  if wt in [200,400,700]:
   s=doc.newSourceDescriptor();s.path=os.path.abspath(p);s.name=weights[wt];s.location={'Weight':wt};doc.addSource(s)
  ins=doc.newInstanceDescriptor();ins.location={'Weight':wt};ins.familyName=fam;ins.styleName=f['name'].getDebugName(17);doc.addInstance(ins)
  dest='kit/Desktop/'+os.path.basename(p)
  subprocess.run([sys.executable,'-m','ttfautohint','-I','-W',p,dest],check=True);web(dest)
 vf=varLib.build(doc)[0]
 buildStatTable(vf,[dict(tag='wght',name='Weight',values=[dict(value=k,name=v,flags=2 if k==400 else 0) for k,v in weights.items()]),dict(tag='ital',name='Italic',values=[dict(value=ital,name='Italic' if ital else 'Roman',flags=0 if ital else 2)])])
 vf['prep']=newTable('prep');vf['prep'].program=Program();vf['prep'].program.fromBytecode(bytes.fromhex('b801ff85b0048d'))
 dest='kit/Variable/MonofurStudio-'+('Italic' if ital else 'Upright')+'-VF.ttf';vf.save(dest);web(dest)
