u='https://documentation-external.onezero.com:4434/RestAPI/onezero-rest-api.html';b,final,h=authed_read(u);s=b.decode(errors='replace');d=LH.fromstring(b)
print('REST HTML bytes',len(b),flush=True)
for e in d.xpath('//select|//script[@src]|//iframe|//a[@href]'):print(LH.tostring(e,encoding='unicode')[:2500],flush=True)
for pattern in ['OZSpecs','10.19','10.18','version','json']:
 for m in list(re.finditer(re.escape(pattern),s))[:8]:print('REST SOURCE',s[max(0,m.start()-100):m.end()+300],flush=True)
extra=Path('work/extra-doc-roots.json');a=json.loads(extra.read_text());a.append(u);extra.write_text(json.dumps(sorted(set(a)),indent=2))
