from urllib.parse import urljoin,urlsplit,urlunsplit
from project_paths import SCRIPTS

extras=json.loads((SCRIPTS / 'extra-doc-roots.json').read_text())
b,u,h=read('https://support.onezero.com/s/regulatory-help');d=LH.fromstring(b)
for src in d.xpath('//script[@src]/@src'):
 target=urljoin(u,src)
 if urlsplit(target).hostname!='support.onezero.com':continue
 if not any(x in target for x in ['app.js','bootstrap.js','component','/l/','/l/']):continue
 try:
  data,_,_=read(target);s=data.decode(errors='replace');matches=[]
  for raw in re.findall(r'https?(?:\\?/){2}documentation[^\s<>\"\'`]+',s):
   raw=raw.replace('\\/','/').replace('&amp;','&').rstrip('\\')
   p=urlsplit(raw)
   if p.hostname in {'documentation-external.onezero.com','documentation.onezero.com'}:matches.append(urlunsplit((p.scheme,p.netloc,p.path,'','')))
  print('SCRIPT',urlsplit(target).path[-100:],'bytes',len(data),'URLs',sorted(set(matches)),flush=True);extras+=matches
 except Exception as e:print('SCRIPT ERROR',type(e).__name__,flush=True)
(SCRIPTS / 'extra-doc-roots.json').write_text(json.dumps(sorted(set(extras)),indent=2))
