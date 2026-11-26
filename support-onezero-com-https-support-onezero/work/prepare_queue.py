import json,pathlib,html,re,hashlib
root=pathlib.Path('outputs/onezero-docs');a=json.loads((root/'online-help/topic-index.json').read_text())
for e in a:
 e['path']=re.sub(r'\\u([0-9a-fA-F]{4})',lambda m:chr(int(m[1],16)),e['path']);e['title']=re.sub(r'\\u([0-9a-fA-F]{4})',lambda m:chr(int(m[1],16)),e['title']);e['url']='https://documentation-external.onezero.com:4434/Hub_help_9_0'+e['path']
 e['filename']=re.sub('[^a-zA-Z0-9_-]+','-',e['title'])[:90]+'-'+hashlib.sha1(e['path'].encode()).hexdigest()[:8]+'.html'
(root/'online-help/topic-index.json').write_text(json.dumps(a,ensure_ascii=False,indent=2))
pathlib.Path('work/download-queue.html').write_text('<!doctype html><title>OneZero local document queue</title><h1>OneZero local document queue</h1>'+''.join('<p>'+html.escape('OZDOC|'+e['url']+'|'+e['filename']+'|ENDDOC')+'</p>' for e in a))
print(len(a))
