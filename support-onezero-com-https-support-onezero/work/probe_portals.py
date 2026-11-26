extra=[]
for portal_path in ['data-source-help','regulatory-help','releasenotes','rest-api']:
 try:
  b,u,h=read('https://support.onezero.com/s/'+portal_path)
  st=b.decode(errors='replace');d=LH.fromstring(b)
  matches=[]
  for raw in re.findall(r'https?(?:\\?/){2}documentation[^\s<>\"\']+',st):
   raw=raw.replace('\\/','/').replace('&amp;','&').rstrip('\\')
   try:
    p=urllib.parse.urlsplit(raw)
    if p.hostname in {'documentation.onezero.com','documentation-external.onezero.com'}:matches.append(urllib.parse.urlunsplit((p.scheme,p.netloc,p.path,'','')))
   except Exception:pass
  print('PORTAL',portal_path,'bytes',len(b),'iframe count',len(d.xpath('//iframe')),'documentation URLs',sorted(set(matches)),flush=True)
  extra.extend(matches)
 except Exception as e:print('PORTAL ERROR',portal_path,type(e).__name__,flush=True)
Path('work/extra-doc-roots.json').write_text(json.dumps(sorted(set(extra)),indent=2))
