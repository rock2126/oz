from lxml import etree
from project_paths import SCRIPTS

metadata=[]
for project in ['Hub_help_9_0','Database','Omni','Hub_feature_books','Reporting']:
 u='https://documentation-external.onezero.com:4434/'+project+'/Data/HelpSystem.xml'
 try:
  b,final,h=authed_read(u);d=etree.fromstring(b);dest=ROOT/'metadata'/project/'HelpSystem.xml';dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
  attrs=dict(d.attrib);print('METADATA',project,attrs,flush=True)
  metadata.append(u)
 except Exception as e:print('METADATA ERROR',project,type(e).__name__,getattr(e,'code',None),flush=True)
extra=(SCRIPTS / 'extra-doc-roots.json');extra.write_text(json.dumps(sorted(set((json.loads(extra.read_text()) if extra.exists() else [])+metadata+['https://documentation-external.onezero.com:4434/Reporting/Content/Home.htm'])),indent=2))
