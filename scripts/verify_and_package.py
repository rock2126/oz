from lxml import html
from urllib.parse import urlsplit,unquote
from PIL import Image
import json,hashlib,zipfile,shutil,tempfile
from pathlib import Path
from project_paths import DOCS, DIST

R=DOCS;M=json.loads((R/'download-manifest.json').read_text());S=json.loads((R/'collection-summary.json').read_text());issues=[]
for u,e in M.items():
 if e.get('status')!='ok':continue
 p=R/e['file'];b=p.read_bytes()
 if len(b)!=e['bytes'] or hashlib.sha256(b).hexdigest()!=e['sha256']:issues.append('Source checksum: '+e['file'])
 # Validate the downloaded image bytes used in document rendering.
 if p.suffix.lower() in ['.png','.jpg','.jpeg','.gif']:
  try:
   with Image.open(p) as im:im.verify()
  except Exception as err:issues.append('Image validation: '+e['file']+' '+type(err).__name__)
local_links=0
pages = {p for folder in (R, R/'reader', R/'rest-api', R/'configuration') for p in folder.glob('*.html')}
# Data scripts and downloads referenced dynamically from JavaScript.
site_files = pages | set((R/'assets').glob('*'))
site_files.update(R/x['file'] for x in json.loads((R/'offline-doc-index.json').read_text()))
site_files.update([R/'search-data.js', R/'rest-api/api-data.js'])
for p in sorted(pages):
 d=html.fromstring(p.read_bytes())
 for value in d.xpath('//*[@href]/@href|//*[@src]/@src'):
  parsed=urlsplit(value)
  if parsed.scheme or parsed.netloc or not parsed.path:continue
  dest=(p.parent/unquote(parsed.path)).resolve();local_links+=1
  site_files.add(dest)
  if not dest.is_file():issues.append('Missing local link: '+str(p.relative_to(R))+' -> '+value)
for f in site_files:
 if not f.resolve().is_relative_to(R) or not f.is_file():issues.append('Invalid site file: '+str(f))
if json.loads((R/'missing-images.json').read_text()):issues.append('Unresolved reader images')
# Every current primary topic and all released portal articles must be present.
assert S['primary_index_downloaded']==605
assert len(json.loads((R/'release-notes/index.json').read_text()))==105
assert S['rest_versions_downloaded']==55
result={'checked_source_files':sum(x.get('status')=='ok' for x in M.values()),'checked_local_links':local_links,'pdf_files':S['pdf_files'],'pdf_pages':S['pdf_pages'],'primary_topics_saved':605,'release_notes_saved':105,'rest_specs_saved':55,'issues':issues}
(R/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print(json.dumps(result,ensure_ascii=False,indent=2))
if issues:raise SystemExit(1)
DIST.mkdir(exist_ok=True)
# Only the rendered pages, search indexes, downloads and linked assets belong on the web.
site = DIST/'site'
notices = [R.parent/'LICENSE', R.parent/'NOTICE']
with tempfile.TemporaryDirectory(dir=DIST) as tmp:
 staged = Path(tmp)/'site'
 for f in sorted(site_files):
  dest = staged/f.relative_to(R)
  dest.parent.mkdir(parents=True,exist_ok=True)
  shutil.copyfile(f,dest)
 for notice in notices:
  shutil.copyfile(notice, staged/notice.name)
 if site.exists():site.rename(Path(tmp)/'previous')
 staged.rename(site)
print('Website',site,'files',len(site_files)+len(notices))
manifest=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p.name!='manifest.json':
  b=p.read_bytes();manifest.append({'file':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
(R/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
archive = DIST / 'onezero-docs.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for notice in notices:
  z.write(notice, 'onezero-docs/' + notice.name)
 for p in sorted(R.rglob('*')):
  if p.is_file():z.write(p,'onezero-docs/' + p.relative_to(R).as_posix())
with zipfile.ZipFile(archive) as z:
 bad=z.testzip();assert bad is None
print('ZIP',archive,'bytes',archive.stat().st_size,'files',len(z.infolist()))
