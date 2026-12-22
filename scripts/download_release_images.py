from project_paths import SCRIPTS

images=[]
for u in json.loads((SCRIPTS / 'release-image-urls.json').read_text()):
 try:
  if urllib.parse.urlsplit(u).hostname!='support.onezero.com':raise ValueError('unexpected host')
  b,final,h=read(u);ctype=h.get('Content-Type','')
  if not ctype.startswith('image/'):raise ValueError('not an image')
  ext={'image/png':'.png','image/jpeg':'.jpg','image/gif':'.gif','image/svg+xml':'.svg'}.get(ctype.split(';')[0],'.img');p=ROOT/'release-notes/assets'/(hashlib.sha1(u.encode()).hexdigest()[:14]+ext);p.parent.mkdir(exist_ok=True);p.write_bytes(b);images.append({'url':u,'file':str(p.relative_to(ROOT)),'status':'ok','content_type':ctype,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
 except Exception as e:images.append({'url':u,'status':'error','error':type(e).__name__})
(ROOT/'release-notes/assets.json').write_text(json.dumps(images,ensure_ascii=False,indent=2));print('RELEASE IMAGES',len(images),'ok',sum(x['status']=='ok' for x in images),flush=True)
