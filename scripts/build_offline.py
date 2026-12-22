from pathlib import Path
from urllib.parse import urlsplit,urlunsplit,urljoin,unquote,quote
from lxml import html,etree
import json,hashlib,re,os,collections
import html as H
from project_paths import DOCS
from build_catalog import article

R=DOCS;M=json.loads((R/'download-manifest.json').read_text());READER=R/'reader';READER.mkdir(exist_ok=True)
def canon(u):
 p=urlsplit(u);return urlunsplit((p.scheme,p.netloc.lower(),quote(unquote(p.path),safe="/!$&'()*+,;=:@-._~"),p.query if p.hostname=='support.onezero.com' else '',''))
# The old help system linked these icons before they moved.
def local_image(url):
 key=canon(url)
 if M.get(key,{}).get('status')=='ok':return M[key]
 for name in ['Advanced','Standard']:
  old=f'/Reporting/Content/Resources/Images/{name}%20Package%20marker.png'
  if key.endswith(old):return M.get(key.replace('/Images/', '/Images/Package%20markers/'))
 if key.endswith('/Hub/Hub%20OLH/Content/Resources/Images/oneZero/pdf_small.png'):
  return M.get(key.replace('/Hub/Hub%20OLH/', '/Hub_help_9_0/'))
def rid(u):return hashlib.sha1(u.encode()).hexdigest()[:14]+'.html'
def rel(dest,base):return quote(os.path.relpath(dest,base),safe="/!$&'()*+,;=:@-._~")
# Portal release notes are preserved as rendered, authenticated documentation.
for e in json.loads((R/'release-notes/index.json').read_text()):
 M[e['url']]={**e,'status':'ok'}
assetfile=R/'release-notes/assets.json'
if assetfile.exists():
 for e in json.loads(assetfile.read_text()):
  if e['status']=='ok':M[e['url']]=e
items=[];missing=[]
for u,r in M.items():
 if r.get('status')!='ok':continue
 ext=Path(r['file']).suffix.lower()
 if ext not in ['.htm','.html','.pdf','.xlsx','.csv','.docx','.txt','.json']:continue
 if ext in ['.htm','.html']:
  d=html.fromstring((R/r['file']).read_bytes());ms=d.xpath('//*[@id="mc-main-content"]') or d.xpath('//main') or d.xpath('//body');node=ms[0] if ms else d
  for e in list(node.xpath('.//script|.//style|.//nav|.//form|.//iframe|.//object|.//embed')):e.drop_tree()
  for e in node.iter():
   for k in list(e.attrib):
    if k.lower().startswith('on') or k.lower() in ['style','srcset','action']:del e.attrib[k]
   if e.tag!='a':e.attrib.pop('href',None)
   if e.tag=='img':
    src=e.get('src','');target=urljoin(u,src);dest=local_image(target)
    if dest and dest.get('status')=='ok':e.set('src',rel(R/dest['file'],READER))
    elif not src.startswith('data:'):
     label=e.get('alt','');e.tag='p';e.attrib.clear();e.set('class','missing-image');e.text='图片未取得：'+(label or target);missing.append({'page':u,'image':target})
   if e.tag=='a':
    if 'MCDropDownHotSpot' in e.get('class',''):
     e.attrib.pop('aria-expanded',None);e.attrib.pop('href',None);continue
    href=e.get('href','')
    if href.startswith(('javascript:','data:')):e.attrib.pop('href',None);continue
    if href and not href.startswith(('#','mailto:')):
     target=urljoin(u,href);key=canon(target);dest=M.get(key);frag=urlsplit(target).fragment
     if dest and dest.get('status')=='ok':e.set('href',(rid(key) if Path(dest['file']).suffix.lower() in ['.htm','.html'] else rel(R/dest['file'],READER))+('#'+frag if frag else ''))
     else:e.set('href',target)
  title=r.get('title') or Path(r['file']).stem
  if node.tag=='body':node.tag='div'
  for video in node.xpath('.//div[@class="video"]'):
   if not len(video) and not (video.text or '').strip():
    link=etree.SubElement(video,'a',href=u,target='_blank',rel='noreferrer')
    link.text='前往官方文档观看视频 ↗'
  body=re.sub(r'(?m)^[ \t]+$', '', html.tostring(node,encoding='unicode'))
  if not node.xpath('self::h1|.//h1'):
   body='<h1>'+H.escape(title)+'</h1>'+body
  local='reader/'+rid(u);text=(R/r['text']).read_text() if r.get('text') else ''
 else:
  title=unquote(Path(r['file']).name);local=r['file'];text=''
 project=urlsplit(u).path.split('/')[1] if '/' in urlsplit(u).path else 'Other'
 cat={'Hub_help_9_0':'Hub Help','Reporting':'Data Source','Reg_Reporting':'Regulatory','Omni':'Omni (legacy)','Database':'Database','Hub_feature_books':'Feature Booklets (legacy)','GatewayAPI':'Gateway API','RestAPI':'REST API','Content':'PDF / Samples'}.get(project,project)
 if urlsplit(u).hostname=='support.onezero.com':cat='Release Notes'
 if ext in ['.htm','.html']:
  article(R/local,title,body,cat,u)
 items.append({'title':title,'url':u,'file':local,'kind':ext[1:].upper(),'category':cat,'text':text})
# Add complete extracted PDF text for full text search.
pdf=R/'pdf-validation.json'
if pdf.exists():
 pd={x['url']:x for x in json.loads(pdf.read_text()) if x.get('text')}
 for x in items:
  if x['url'] in pd:x['text']=(R/pd[x['url']]['text']).read_text()
(R/'offline-doc-index.json').write_text(json.dumps([{k:v for k,v in x.items() if k!='text'} for x in items],ensure_ascii=False,indent=2))
(R/'search-data.js').write_text('const DOCUMENTS = '+json.dumps(items,ensure_ascii=False).replace('\u2028','\\u2028').replace('\u2029','\\u2029')+';')
(R/'missing-images.json').write_text(json.dumps(missing,ensure_ascii=False,indent=2))
print('Offline items',len(items),'reader pages',sum(x['kind'] in ['HTM','HTML'] for x in items),'missing image references',len(missing))
