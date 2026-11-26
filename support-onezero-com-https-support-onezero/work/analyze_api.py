from pathlib import Path
import json,re,collections,html
root=Path('outputs/onezero-docs'); api=root/'rest-api';j=json.loads((api/'10.18.0-v1.39.json').read_text())
verbs={'get','put','patch','post','delete'};ops=[]
for path,methods in j['paths'].items():
 for method,o in methods.items():
  if method in verbs:ops.append(dict(path=path,method=method.upper(),**o))
(api/'operations.json').write_text(json.dumps(ops,ensure_ascii=False,indent=2))
(api/'api-guide.md').write_text('# oneZero REST API 10.18.0-v1.39\n\n'+'\n\n'.join('# '+t['name']+'\n\n'+t.get('description','') for t in j.get('tags',[])))
ref=['# 完整 REST API 操作索引','',f"共 {len(ops)} 个操作，路径前缀 `/api/rest`。原始请求和响应 schema 见 `10.18.0-v1.39.json`。",'','| 方法 | 路径 | 功能 | 标签 |','|---|---|---|---|']
for o in ops:ref.append('| '+o['method']+' | `'+o['path']+'` | '+o.get('summary','').replace('|','\\|')+' | '+', '.join(o.get('tags',[]))+' |')
(api/'operation-index.md').write_text('\n'.join(ref))
def resolve(s):
 if '$ref' in s:return j['definitions'].get(s['$ref'].rsplit('/',1)[-1],s)
 return s
resources=[]
for o in ops:
 if o['method']!='POST' or not o['path'].startswith('/settings/') :continue
 body=next((p.get('schema',{}) for p in o.get('parameters',[]) if p.get('in')=='body'),{})
 if not body:continue
 resources.append({'path':o['path'],'tags':o.get('tags',[]),'schema':body,'description':o.get('description','')})
for p in sorted(set(o['path'] for o in ops if o['path'].startswith('/settings/') and o['method']=='GET')):
 if not any(r['path']==p for r in resources) and not '{' in p:print('GETONLY',p)
(api/'settings-resources.json').write_text(json.dumps(resources,ensure_ascii=False,indent=2))
md=['# Hub Settings 资源与字段目录','',f'{len(resources)} 个可创建的资源集合。字段来自本次下载的官方 OpenAPI，包含嵌套配置、枚举与默认值。','']
def fields(s,prefix='',depth=0):
 s=resolve(s)
 if s.get('type')=='array':return fields(s.get('items',{}),prefix+'[]',depth)
 rows=[]
 for k,v in s.get('properties',{}).items():
  v=resolve(v); key=prefix+'.'+k if prefix else k
  fmt=v.get('format',''); typ=v.get('type','object')+(' / '+fmt if fmt else '')
  desc=re.sub('<[^>]+>','',v.get('description','')).replace('|','\\|').replace('\n','<br>')
  rows.append('| `'+key+'` | '+typ+' | '+('是' if k in s.get('required',[]) else '')+' | '+str(v.get('default','')).replace('|','\\|')+' | '+', '.join(str(x) for x in v.get('enum',[])).replace('|','\\|')+' | '+desc+' |')
  if depth<12 and ('properties' in v or 'items'in v):rows.extend(fields(v,key,depth+1))
 return rows
for r in resources:
 md+=['## '+r['path'],'','标签：'+', '.join(r['tags']),'','| 字段 | 类型 | 必填 | 默认值 | 枚举 | 含义 |','|---|---|---|---|---|---|']+fields(r['schema'])+['']
(api/'settings-field-catalog.md').write_text('\n'.join(md))
print('Operations',len(ops),'Resource collections',len(resources),'Field rows',sum(x.startswith('| `') for x in md))
for r in resources:print(r['path'])
