from pathlib import Path
from lxml import html as LH
from urllib.parse import urlsplit,unquote,quote,urlunsplit
import json,hashlib,re,collections,sys,os
sys.path.insert(0,'work/python-libs');import markdown
R=Path('outputs/onezero-docs');M=json.loads((R/'download-manifest.json').read_text());P=json.loads((R/'pdf-validation.json').read_text());V=json.loads((R/'rest-api/versions.json').read_text());rel=json.loads((R/'release-notes/index.json').read_text())
def canon(u):
 p=urlsplit(u);return urlunsplit((p.scheme,p.netloc.lower(),quote(unquote(p.path),safe="/!$&'()*+,;=:@-._~"),'',''))
# Collect the topic paths declared by the official navigation files.
TOC={}
for u,x in M.items():
 if x.get('status')!='ok' or '/Data/Tocs/' not in u:continue
 for z in re.findall(r"['\"](/Content/(?:\\.|[^'\"\\])+\.(?:htm|html))['\"]",(R/x['file']).read_text()):
  z=re.sub(r'\\u([0-9a-fA-F]{4})',lambda x:chr(int(x[1],16)),z).replace("\\'","'");v=canon(u.split('/Data/')[0]+z);TOC[v]=u.split('/')[3]
missing=[{'url':u,'project':p,'error':M.get(u,{}).get('error','not fetched')} for u,p in TOC.items() if M.get(u,{}).get('status')!='ok']
files=collections.Counter(Path(x['file']).suffix.lower() for x in M.values() if x.get('status')=='ok');docs_errors=[{'url':u,**x} for u,x in M.items() if x.get('status')!='ok' and Path(unquote(urlsplit(u).path)).suffix.lower() in {'.htm','.html','.pdf','.csv','.xlsx','.xls','.docx','.zip','.json'}]
versions=[]
for e in V:
 record=M.get(canon(e['url']),{});v={**e,'status':record.get('status'),'file':record.get('file')}
 if record.get('status')=='ok':
  raw=(R/record['file']).read_text()
  try:d=json.loads(raw);v['strict_json']=True
  except json.JSONDecodeError:
   # Official legacy files contain trailing commas. Keep originals and generate a separate strict copy.
   out=[];quoted=False;escape=False;removed=0
   for i,ch in enumerate(raw):
    if quoted:
     out.append(ch)
     if escape:escape=False
     elif ch=='\\':escape=True
     elif ch=='"':quoted=False
    else:
     if ch=='"':quoted=True
     if ch==',' and raw[i+1:].lstrip().startswith((']', '}')):removed+=1;continue
     out.append(ch)
   d=json.loads(''.join(out));dest=R/'rest-api/normalized'/(e['name']+'.json');dest.parent.mkdir(exist_ok=True);dest.write_text(json.dumps(d,ensure_ascii=False,indent=2));v.update(strict_json=False,normalized_file=str(dest.relative_to(R)),removed_trailing_commas=removed)
  v.update(info=d.get('info',{}),path_count=len(d.get('paths',{})))
 versions.append(v)
(R/'rest-api/versions.json').write_text(json.dumps(versions,ensure_ascii=False,indent=2))
S={'retrieved_date':'2026-11-04','html_documents':files['.htm']+files['.html'],'release_notes':len(rel),'pdf_files':files['.pdf'],'pdf_unique_contents':len({x['sha256'] for x in M.values() if x.get('status')=='ok' and x['file'].lower().endswith('.pdf')}),'pdf_pages':sum(x.get('pages',0) for x in P),'csv_samples':files['.csv'],'xlsx_files':files['.xlsx'],'legacy_specs_normalized':sum(x.get('strict_json') is False for x in versions),'rest_versions':len(V),'rest_versions_downloaded':sum(x['status']=='ok' for x in versions),'toc_unique_topics':len(TOC),'toc_downloaded_topics':len(TOC)-len(missing),'toc_missing':missing,'source_files':sum(x['status']=='ok' for x in M.values()),'source_bytes':sum(x.get('bytes',0) for x in M.values()),'source_document_errors':len(docs_errors),'source_asset_or_metadata_errors':sum(x.get('status')!='ok' for x in M.values())-len(docs_errors),'primary_index_topics':605,'primary_index_downloaded':sum(M.get(canon(e['url']),{}).get('status')=='ok' for e in json.loads((R/'online-help/topic-index.json').read_text()))}
(R/'collection-summary.json').write_text(json.dumps(S,ensure_ascii=False,indent=2))
status=['# 抓取范围、完整性与失效链接','','日期：2026-11-04。范围：官方门户可见文档入口、各帮助系统发布的导航目录、正文中的同站文档与图片附件，以及门户可见的全部 105 篇发布说明。保留不同版本，未将旧版内容当作目标 Hub 的当前能力。','',f"- 已取得 {S['html_documents']} 个 HTML 文档、105 篇发布说明、{S['pdf_files']} 个 PDF 文件（{S['pdf_unique_contents']} 份独立 PDF 内容），合计 {S['pdf_pages']} 页。",f"- 已取得 {S['rest_versions_downloaded']}/{S['rest_versions']} 个公开列出的 REST 规范版本，9 个 CSV 样例与 1 个 XLSX。",f"- 原始 Hub 主题索引 605/605 正文完整；各帮助系统合计官方导航 {S['toc_downloaded_topics']}/{S['toc_unique_topics']} 个不同主题正文已取得。",'- 7 个官方旧版 REST 文件含末尾逗号，非严格 JSON；保留官方原文件，并另存 `rest-api/normalized/` 解析兼容副本。',
'- PDF 已逐个解析验证；三个样本封面已渲染核对。原始 PDF 未修改。','- HTML 有原始源文件和可离线阅读的版本；离线阅读页保留正文与表格，下载到的图片使用本地副本。','- 尚不可取得的正式目录条目和正文链接列于下方；不把错误页保存为有效文档。皮肤图标、可选元数据与空脚本的失败另计，不影响已保存正文。','','## 未取得的正式导航主题','','| 主题 URL | 结果 |','|---|---|']
status += ['| '+x['url']+' | '+x['error']+' |' for x in missing]
status+=['','## 正文中的失效或不可访问文档链接','','这些旧路径或备用域名链接来自官方内容。对应内容可能已在新位置保存；只有原 URL 成功返回才算该 URL 下载成功。','','| 原始 URL | 结果 |','|---|---|']+['| '+x['url']+' | '+x['error'].replace('|','\\|')+' |' for x in docs_errors]
status+=['','## 版本差异','','门户发布说明的最新 Hub 为 **10.19.0（2026 年 11 月）**；REST 页面公开版本列表的首项仍为 **10.18.0-v1.39**，未列出 10.19 规范。10.19 发布说明明示新增 MarginPlus Commission Profiles 的 REST 管理，因此 10.18 的缺失不等于后续版本不支持。','','离线索引不会假定可穷举服务器上未链接、未公开的文件。所有成功文件均有大小和 SHA-256；失败 URL 保留在 `download-manifest.json`。']
(R/'抓取完整性与失效链接.md').write_text('\n'.join(status))
report=R/'Hub-REST-API分析.md';t=report.read_text();start=t.index('## 已保存资料与完整性');end=t.index('## 配置能力对应')
t=t[:start]+f'''## 已保存资料与完整性

- 已下载 **{S['html_documents']} 个 HTML 文档**，另保存 **105 篇门户发布说明**。
- 已下载 **{S['pdf_files']} 个 PDF 文件**（按内容哈希去重 {S['pdf_unique_contents']} 份），共 **{S['pdf_pages']} 页**，均成功解析；另有 9 个 CSV 样例与 1 个 XLSX。
- 已下载 REST 页面列出的全部 **55 个规范版本**；公开列表首项为 **10.18.0-v1.39**。本报告的 191 个路径、376 个操作、259 个 Settings 操作与 43 类资源，均针对这一版本。
- 最新公开 Hub 发布说明为 **10.19.0（2026 年 11 月）**，但 REST 版本列表尚未列出 10.19 的规范。该发布说明明确新增 MarginPlus Commission Profiles 的 REST 管理，不能据 10.18 schema 的缺失判断后续版本不支持。
- 原始 Hub 索引 **605/605** 篇正文取得；各帮助系统官方导航合计 **{S['toc_downloaded_topics']}/{S['toc_unique_topics']}** 个不同主题取得。仍有 {len(missing)} 个正式导航主题返回错误，详情见 `抓取完整性与失效链接.md`。
- 已整理 **36 个 Hub 一级设置模块**与 **232 篇设置主题**的 API 对应矩阵，见 `Hub功能与API覆盖矩阵.md`。
- 已生成 43 类资源的 **615 条字段路径**说明。不同资源中重复字段分别保留。
- 可从 `index.html` 搜索正文、PDF 提取文本和发布说明，并直接打开离线阅读页。原始文件位于 `source/`，成功/失败清单位于 `download-manifest.json`。

''' +t[end:]
t=t.replace('MarginPlus Accounts:','MarginPlus Accounts:')
t=t.replace('当前规格显示的 Hub/API 组合是 `10.18.0-v1.39`；','本次公开 REST 列表首项的 Hub/API 组合是 `10.18.0-v1.39`（另有 Hub 10.19 发布说明，但未列出对应 Swagger）；')
t+='''

## 最新版本对接前需要补齐的内容

Hub 10.19 发布说明新增 Forward Strips、软交易截止时间、按 USD 基础货币对分解远期风险、不对称 Volume Bands，以及 MarginPlus Commission Profiles REST 管理。其具体字段和端点路径不能从 10.18 Swagger 推测，接入时应从目标 Hub 获取 schema 或对应版本规范。

这些更新进一步说明：可以使用原始设置通道覆盖更多配置，但“所有配置文件”不等于“所有界面功能、交易动作、安装部署与外部系统操作”。应按目标 Hub 版本、许可证和权限逐项确认。
'''
report.write_text(t)
coverage=R/'Hub功能与API覆盖矩阵.md';c=coverage.read_text();c=c.replace('MarginPlus Settings | 细分资源覆盖部分','MarginPlus Settings | 细分资源覆盖部分');c=c.replace('Commission/Global/Liquidity 等不可直接认定独立 CRUD 已齐全。','本矩阵依据 10.18 规范；10.19 发布说明另确认 Commission Profiles 的 REST 管理。Global/Liquidity 等仍需实例 schema 核对。');coverage.write_text(c)
# Standalone HTML rendering of review reports and API guides.
style='body{font:16px/1.7 system-ui;max-width:1250px;margin:35px auto;padding:0 24px;color:#203c50}h1,h2,h3{line-height:1.3;color:#103b58}table{border-collapse:collapse;display:block;overflow:auto;width:100%;font-size:14px}th,td{border:1px solid #ccdce6;padding:8px 12px;text-align:left;vertical-align:top}th{background:#edf4f8}a{color:#1469a0}pre{background:#eef4f7;padding:20px;white-space:pre-wrap}code{font-family:ui-monospace,monospace}blockquote{border-left:4px solid #bcd3e1;padding-left:15px}'
for p in [report,coverage,R/'抓取完整性与失效链接.md',R/'rest-api/api-guide.md',R/'rest-api/operation-index.md',R/'rest-api/settings-field-catalog.md']:
 body=markdown.markdown(p.read_text(),extensions=['tables','fenced_code']);dest=p.with_suffix('.html');indexrel=os.path.relpath(R/'index.html',dest.parent);dest.write_text('<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>'+p.stem+'</title><style>'+style+'</style><a href="'+indexrel+'">← 文档索引</a>'+body+'</html>')
print(json.dumps(S,ensure_ascii=False,indent=2))
