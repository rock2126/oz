from http.server import HTTPServer,BaseHTTPRequestHandler
from urllib.parse import parse_qs
from pathlib import Path
import json,hashlib,re,html
from project_paths import DOCS

R=DOCS;R.mkdir(exist_ok=True)
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*args):pass
 def do_GET(self):
  data=b'''<!doctype html><meta charset="utf-8"><title>Local document export</title><h1>Save captured documentation locally</h1><form method="post" action="/save"><label for="payload">Document export JSON</label><textarea id="payload" name="payload" rows="12" cols="100"></textarea><p><button type="submit">Save documents</button></p></form>''';self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers();self.wfile.write(data)
 def do_POST(self):
  if self.path!='/save':self.send_error(404);return
  try:
   form=parse_qs(self.rfile.read(int(self.headers['Content-Length'])).decode());data=json.loads(form['payload'][0]);notes=data['articles'];dest=R/'release-notes';(dest/'source').mkdir(parents=True,exist_ok=True);(dest/'text').mkdir(exist_ok=True);idx=[]
   for e in notes:
    filename=re.sub('[^A-Za-z0-9._-]+','-',e['title']).strip('-')+'.html';(dest/'source'/filename).write_text(e['html']);t=Path(filename).with_suffix('.txt').name;(dest/'text'/t).write_text(e['text']);idx.append({k:v for k,v in e.items() if k not in ['html','text']}|{'file':'release-notes/source/'+filename,'text':'release-notes/text/'+t,'bytes':len(e['html'].encode()),'sha256':hashlib.sha256(e['html'].encode()).hexdigest()})
   (dest/'index.json').write_text(json.dumps(idx,ensure_ascii=False,indent=2));(dest/'directory.json').write_text(json.dumps(data['index'],ensure_ascii=False,indent=2));msg=f'Saved {len(notes)} release notes locally.';print(msg,flush=True)
   self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.end_headers();self.wfile.write(('<h1>'+html.escape(msg)+'</h1>').encode())
  except Exception as e:self.send_error(400,type(e).__name__)
HTTPServer(('127.0.0.1',8766),Handler).serve_forever()
