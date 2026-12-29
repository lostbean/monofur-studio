exec(open('build.py').read().split('for ital in [0,1]:')[0])
import glob
for p in glob.glob('kit/*/*.ttf'):
 f=TTFont(p);it=int('Italic' in p);wt=f['OS/2'].usWeightClass
 for tab in f['cmap'].tables:
  if tab.isUnicode():tab.cmap[160]=tab.cmap[32]
 if 'fvar' not in f:
  buildStatTable(f,[dict(tag='wght',name='Weight',values=[dict(value=wt,name=weights[wt],flags=2 if wt==400 else 0)]),dict(tag='ital',name='Italic',values=[dict(value=it,name='Italic' if it else 'Roman',flags=0 if it else 2)])],macNames=False)
 f['name'].names=[n for n in f['name'].names if n.platformID==3]
 if 'kern' in f:del f['kern']
 if it:f['hhea'].caretSlopeRun=268;f['hhea'].caretSlopeRise=1000
 f['OS/2'].recalcAvgCharWidth(f)
 if not it:
  for v in f['STAT'].table.AxisValueArray.AxisValue:
   if v.AxisIndex==1:v.Format=3;v.LinkedValue=1
 if 'gvar' in f:
  for n in f.getGlyphOrder():
   if n.startswith('glyph') and n not in f.getBestCmap().values():f['gvar'].variations[n]=[]
 f.save(p);web(p)
