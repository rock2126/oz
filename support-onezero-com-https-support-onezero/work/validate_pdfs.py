from pathlib import Path
from pypdf import PdfReader
import json
R=Path('outputs/onezero-docs');m=json.loads((R/'download-manifest.json').read_text());prev=json.loads((R/'pdf-validation.json').read_text()) if (R/'pdf-validation.json').exists() else [];cache={x['file']:x for x in prev};result=[]
for u,r in m.items():
 if r.get('status')!='ok' or not r.get('file','').lower().endswith('.pdf'):continue
 if r['file'] in cache:result.append(cache[r['file']]);continue
 try:
  reader=PdfReader(R/r['file']);txt='\n\n'.join(p.extract_text() or '' for p in reader.pages);dest=R/'text'/('pdf-'+r['sha256'][:14]+'.txt');dest.write_text(txt);result.append({'url':u,'file':r['file'],'pages':len(reader.pages),'text':str(dest.relative_to(R)),'characters':len(txt)})
 except Exception as e:result.append({'url':u,'file':r['file'],'error':type(e).__name__})
(R/'pdf-validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print('PDF count',len(result),'pages',sum(x.get('pages',0) for x in result),'errors',sum('error'in x for x in result))
