from pathlib import Path
from urllib.parse import urlsplit,urlunsplit,urljoin,unquote,quote
from lxml import html,etree
import json,hashlib,re,os,collections
import html as H
R=Path('outputs/onezero-docs');M=json.loads((R/'download-manifest.json').read_text());READER=R/'reader';READER.mkdir(exist_ok=True)
def canon(u):
 p=urlsplit(u);return urlunsplit((p.scheme,p.netloc.lower(),quote(unquote(p.path),safe="/!$&'()*+,;=:@-._~"),p.query if p.hostname=='support.onezero.com' else '',''))
def rid(u):return hashlib.sha1(u.encode()).hexdigest()[:14]+'.html'
def rel(dest,base):return quote(os.path.relpath(dest,base),safe="/!$&'()*+,;=:@-._~")
style='''body{font:16px/1.65 system-ui,-apple-system,sans-serif;color:#223c4d;max-width:1150px;margin:30px auto;padding:0 24px}header{border-bottom:1px solid #ccdbe4;margin-bottom:30px;padding-bottom:16px}a{color:#075d9b;overflow-wrap:anywhere}img{max-width:100%;height:auto}table{border-collapse:collapse;max-width:100%;display:block;overflow:auto;font-size:14px}td,th{border:1px solid #ccdbe4;padding:8px;vertical-align:top}th{background:#eaf2f7}pre,code{font-family:ui-monospace,monospace}pre{white-space:pre-wrap;background:#edf3f7;padding:18px;overflow:auto}.dropDownBody,.MCDropDownBody{display:block!important}h1,h2,h3,h4{line-height:1.3;color:#0d3653}h2{margin-top:2em}.source{font-size:13px;color:#647785}.missing-image{padding:12px;background:#fff0d5}li{margin:.35em 0}'''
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
    src=e.get('src','');target=urljoin(u,src);key=canon(target);dest=M.get(key)
    if dest and dest.get('status')=='ok':e.set('src',rel(R/dest['file'],READER))
    elif not src.startswith('data:'):
     label=e.get('alt','');e.tag='p';e.attrib.clear();e.set('class','missing-image');e.text='图片未取得：'+(label or target);missing.append({'page':u,'image':target})
   if e.tag=='a':
    href=e.get('href','')
    if href.startswith(('javascript:','data:')):e.attrib.pop('href',None);continue
    if href and not href.startswith(('#','mailto:')):
     target=urljoin(u,href);key=canon(target);dest=M.get(key);frag=urlsplit(target).fragment
     if dest and dest.get('status')=='ok':e.set('href',(rid(key) if Path(dest['file']).suffix.lower() in ['.htm','.html'] else rel(R/dest['file'],READER))+('#'+frag if frag else ''))
     else:e.set('href',target)
  title=r.get('title') or Path(r['file']).stem
  body=html.tostring(node,encoding='unicode')
  out=READER/rid(u);out.write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>'+H.escape(title)+'</title><style>'+style+'</style><header><a href="../index.html">← 文档索引</a><h1>'+H.escape(title)+'</h1><p class="source">官方来源：<a href="'+H.escape(u,quote=True)+'">'+H.escape(u)+'</a> · 保存日期：2026-11-04</p></header><article>'+body+'</article></html>')
  local='reader/'+rid(u);text=(R/r['text']).read_text() if r.get('text') else ''
 else:
  title=unquote(Path(r['file']).name);local=r['file'];text=''
 project=urlsplit(u).path.split('/')[1] if '/' in urlsplit(u).path else 'Other'
 cat={'Hub_help_9_0':'Hub Help','Reporting':'Data Source','Reg_Reporting':'Regulatory','Omni':'Omni (legacy)','Database':'Database','Hub_feature_books':'Feature Booklets (legacy)','GatewayAPI':'Gateway API','RestAPI':'REST API','Content':'PDF / Samples'}.get(project,project)
 if urlsplit(u).hostname=='support.onezero.com':cat='Release Notes'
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
