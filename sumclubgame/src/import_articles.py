"""Read-only import of editorial DOCX and publication notes into website data."""
from pathlib import Path
from zipfile import ZipFile
import xml.etree.ElementTree as ET
from html import escape
import re,json,textwrap
ROOT=Path(__file__).resolve().parents[1]
SOURCE=Path('/Users/mac/Documents/ChatGPT/article writing/projects/sumclubgame.it.com/articles/2026-12-18-基础页面/最终版本')
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
N={'w':W}
def tag(x):return '{'+W+'}'+x
def text(el):return ''.join(t.text or '' for t in el.iter(tag('t')))
def read_doc(path):
 with ZipFile(path) as z:
  root=ET.fromstring(z.read('word/document.xml'))
  rels={}
  if 'word/_rels/document.xml.rels' in z.namelist():
   rels={e.get('Id'):e.get('Target') for e in ET.fromstring(z.read('word/_rels/document.xml.rels'))}
  def inline(el):
   if el.tag==tag('t'):return escape(el.text or '')
   if el.tag==tag('br'):return '<br>'
   if el.tag==tag('tab'):return ' '
   val=''.join(inline(c) for c in el if c.tag not in (tag('pPr'),tag('rPr')))
   if el.tag==tag('hyperlink'):
    target=rels.get(el.get('{'+R+'}id'),'')
    if target.startswith('https://') or target.startswith('http://'):
     return '<a href="'+escape(target,quote=True)+'">'+val+'</a>'
   return val
  blocks=[]
  for el in root.find('w:body',N):
   if el.tag==tag('p'):
    if not text(el).strip():continue
    sty=el.find('w:pPr/w:pStyle',N)
    style=sty.get(tag('val'),'') if sty is not None else ''
    t={'Heading1':'h1','Heading2':'h2','Heading3':'h3','Heading4':'h4','Quote':'blockquote','IntenseQuote':'blockquote'}.get(style,'p')
    blocks.append('<'+t+'>'+inline(el)+'</'+t+'>')
   elif el.tag==tag('tbl'):
    rows=[]
    for tr in el.findall('w:tr',N):
     rows.append('<tr>'+''.join('<td>'+ '<br>'.join(inline(p) for p in tc.findall('w:p',N))+'</td>' for tc in tr.findall('w:tc',N))+'</tr>')
    blocks.append('<div class="table-wrap"><table>'+''.join(rows)+'</table></div>')
  return blocks
def metadata(p):
 s=p.read_text()
 def field(pattern,default=''):
  m=re.search(pattern,s,re.M|re.I)
  return m.group(1).strip() if m else default
 title=field(r'^(?:-\s*)?(?:SEO )?Title\s*(?:[（(]\d+[）)])?\s*(?:—\s*|\s+)(.+)$')
 desc=field(r'^(?:-\s*)?Description\s*(?:[（(]\d+[）)])?\s*(?:—\s*|\s+)(.+)$')
 chunks=re.split(r'(?m)^### Hình \d+[^\n]*\n|(?m:^## (?!Gợi ý hình ảnh)[^\n]*\n)',s)
 imgs=[]
 for chunk in chunks[1:]:
  alt=re.search(r'(?im)^\s*(?:-\s*)?ALT[^\n]*?[（(]\d+[）)]\s*(?:—\s*)?([^\n]+)',chunk)
  if not alt:continue
  ttl=re.search(r'(?im)^\s*(?:-\s*)?Title\s*[（(]\d+[）)]\s*(?:—\s*)?([^\n]+)',chunk)
  sub=re.search(r'(?im)^\s*(?:-\s*)?(?:Chủ đề|主题)\s*[（(]\d+[）)]\s*(?:—\s*)?([^\n]+)',chunk)
  imgs.append({'alt':alt.group(1).strip(),'title':ttl.group(1).strip() if ttl else alt.group(1).strip(),'subject':sub.group(1).strip() if sub else alt.group(1).strip()})
 return title,desc,imgs[:3]
def draw(path,label,number):
 lines=textwrap.wrap(label,width=39)[:3]
 txt=''.join(f'<text x="400" y="{142+i*31}" text-anchor="middle" font-family="Arial,sans-serif" font-size="23" fill="#f6dfac">{escape(line)}</text>' for i,line in enumerate(lines))
 panels=''.join(f'<rect x="{90+i*235}" y="260" width="205" height="55" rx="12" fill="#623044" stroke="#c99c58"/><text x="{192+i*235}" y="293" text-anchor="middle" fill="#f6dfac" font-family="Arial" font-size="17">{word}</text>' for i,word in enumerate(['Thông tin','Nguồn','Đối chiếu']))
 path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 360"><defs><linearGradient id="b" x2="1" y2="1"><stop stop-color="#30172a"/><stop offset="1" stop-color="#722a35"/></linearGradient></defs><rect width="800" height="360" rx="18" fill="url(#b)"/><rect x="16" y="16" width="768" height="328" rx="14" fill="none" stroke="#c79551"/><text x="400" y="75" text-anchor="middle" font-family="Georgia" font-size="30" fill="#efc47a">SumClub · {number:02d}</text>{txt}{panels}</svg>')
if __name__=='__main__':
 data={}
 for p in sorted(SOURCE.glob('*/*.docx')):
  blocks=read_doc(p)
  end=next((i for i,b in enumerate(blocks) if i>0 and b.startswith('<h1>')),len(blocks))
  blocks=blocks[:end]  # Publication notes are stored separately from article prose.
  title,desc,imgs=metadata(p.with_name('publication.md'))
  slug=p.stem.split('-',1)[1]; slug='' if slug=='trang-chu' else slug
  if not title or not desc or len(imgs)!=3:raise ValueError((p.name,title,desc,len(imgs)))
  folder=ROOT/'assets'/p.stem
  files=sorted(folder.glob('*.webp'))
  if p.stem=='03-casino':
   files=[folder/('casino-sumclub-'+n+'.webp') for n in ['hinh-thuc','giao-dien','phien-ban']]
  else:
   files=sorted(files,key=lambda f: int(re.search(r'-(\d+)\.webp$',f.name).group(1)))
  if len(files)!=3 or not all(f.is_file() for f in files):raise ValueError(('Missing supplied images',folder,files))
  for im,f in zip(imgs,files):
   im['src']=f.relative_to(ROOT/'assets').as_posix()
  data[slug]={'title':title,'description':desc,'blocks':blocks,'images':imgs}
 (ROOT/'src'/'articles.json').write_text(json.dumps(data,ensure_ascii=False,indent=2))
