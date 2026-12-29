from fontTools.ttLib import TTFont
import uharfbuzz as hb, glob,unicodedata as ud,io
from PIL import ImageFont
for path in sorted(glob.glob('kit/*/*.*tf')+glob.glob('kit/Web/*.woff2')):
 f=TTFont(path);cm=f.getBestCmap()
 assert all(k in cm for k in range(0x2500,0x25a0))
 assert all(f['glyf'][n].numberOfContours for k,n in cm.items() if k not in (32,160))
 assert all(f['hmtx'][n][0]==(0 if ud.category(chr(k))=='Mn' else 1200) for k,n in cm.items())
 f.flavor=None;file=io.BytesIO();f.save(file);font=hb.Font(hb.Face(file.getvalue()))
 def shape(s):
  b=hb.Buffer();b.add_str(s);b.guess_segment_properties();hb.shape(font,b,{'dlig':True,'zero':True});assert all(i.codepoint for i in b.glyph_infos)
  if s in ['===','!=','->','=>','<=','>=','|>']:
   assert f.getGlyphName(b.glyph_infos[0].codepoint).startswith('code')
   assert all(f.getGlyphName(g.codepoint)=='code.pad' for g in b.glyph_infos[1:])
   assert all(g.x_advance==1200 for g in b.glyph_positions)
  return len(b.glyph_infos),sum(i.x_advance for i in b.glyph_positions)
 for w in ([200,315,400,563,700] if 'fvar' in f else [f['OS/2'].usWeightClass]):
  font.set_variations({'wght':w})
  for s in ['===','!=','->','=>','<=','>=','|>']:assert shape(s)==(len(s),len(s)*1200),(s,shape(s))
  for s in ['São João','Țară Șșț','Kraków','München','Ελλάδα','Україна','Français','España','• ◦ ▪ ▫ ☑ ✓','0']:
   assert shape(s)[1]==1200*len(s)
   assert shape(ud.normalize('NFD',s))[1]==1200*len(s)
  assert shape('q\u0301')[1]==1200
 for size in range(11,19):
  face=ImageFont.truetype(io.BytesIO(file.getvalue()),size)
  assert face.getmask('ABC São 0123 ✓ • ┌─┐').getbbox()
 print(path,len(cm),'OK')
