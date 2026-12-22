from pathlib import Path
import json,subprocess,shutil
from PIL import Image,ImageOps,ImageDraw
from project_paths import DOCS, SCRIPTS

r=DOCS;a=json.loads((r/'pdf-validation.json').read_text());p=(SCRIPTS / 'pdf-review');p.mkdir(exist_ok=True)
tool = shutil.which('pdftoppm') or Path.home() / '.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/override/pdftoppm'
chosen=[a[0],a[3],a[5]];images=[]
for i,e in enumerate(chosen):
 out=p/str(i);subprocess.run([tool,'-f','1','-singlefile','-scale-to','1100','-png',str(r/e['file']),str(out)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 im=Image.open(str(out)+'.png').convert('RGB');im.thumbnail((460,650));box=Image.new('RGB',(500,700),'#dfe6eb');box.paste(im,((500-im.width)//2,30));ImageDraw.Draw(box).text((15,680),Path(e['file']).name[:60],fill='black');images.append(box)
canvas=Image.new('RGB',(1500,700),'white')
for i,im in enumerate(images):canvas.paste(im,(i*500,0))
canvas.save(p/'samples.png');print(p/'samples.png')
