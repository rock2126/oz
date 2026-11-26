b,u,h=read('https://support.onezero.com/s/releasenotes');d=LH.fromstring(b)
for src in d.xpath('//script[@src]/@src'):
 target=urllib.parse.urljoin(u,src)
 if '/app.js' not in target:continue
 data,_,_=read(target);s=data.decode(errors='replace')
 for pattern in ['ReleaseNotesLanding','releaseNotesLanding','releaseType','releaseVersion','ArticleTemplate','getReleaseNotes','getArticles']:
  matches=list(re.finditer(re.escape(pattern),s))
  print('PATTERN',pattern,'count',len(matches),flush=True)
  for m in matches[:4]:print(s[max(0,m.start()-250):m.end()+500],flush=True)
