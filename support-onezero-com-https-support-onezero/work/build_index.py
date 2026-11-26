from pathlib import Path
import json,html,zipfile
root=Path('outputs/onezero-docs');topics=json.loads((root/'online-help/topic-index.json').read_text());docs=json.loads((root/'library/document-index.json').read_text())
rows=[]
for e in topics:
 rows.append('<tr><td>'+html.escape(e['title'])+'</td><td>'+('Hub Settings' if '/Settings/' in e['path'] else 'Feature Booklets' if '/FeatureBooklets/' in e['path'] else 'Other')+'</td><td><a href="'+html.escape(e['url'],quote=True)+'">官方正文</a></td><td>已索引，正文待下载</td></tr>')
librows=['<li><a href="'+html.escape(e['url'],quote=True)+'">'+html.escape(e['title'])+'</a></li>' for e in docs if e['url'].startswith('https:')]
s='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>oneZero 文档与 API 研究</title><style>body{font:15px/1.7 system-ui;max-width:1300px;margin:35px auto;padding:0 25px;color:#18344a}h1,h2{line-height:1.3}a{color:#1768a3}table{width:100%;border-collapse:collapse}td,th{padding:9px 12px;text-align:left;border-bottom:1px solid #dbe4ea}th{background:#edf3f7;position:sticky;top:0}input{padding:12px;width:95%;font:inherit;margin:12px 0}aside{padding:18px;background:#edf3f7;border-radius:8px}</style><h1>oneZero 文档与 REST API 研究</h1><p>核对日期：2026-11-04 · REST 版本：10.18.0-v1.39</p><aside>REST 规范已完整保存，共 191 个路径、376 个操作；Settings 有 43 类可创建资源集合。在线帮助主题索引共有 605 条。全站正文、PDF 与样例尚未全量下载；以下索引状态明确标记这一点。</aside><h2>研究结果与完整规范</h2><ul><li><a href="Hub-REST-API分析.md">中文分析报告</a></li><li><a href="rest-api/10.18.0-v1.39.json">官方完整 Swagger JSON</a></li><li><a href="rest-api/api-guide.md">认证、配置、并发、幂等与版本日志</a></li><li><a href="rest-api/operation-index.md">376 个操作索引</a></li><li><a href="rest-api/settings-field-catalog.md">43 类 Settings 配置资源与 615 条字段路径</a></li></ul><h2>已保存的帮助正文</h2><ul>'''
for p in sorted((root/'online-help').glob('*.txt')):s+='<li><a href="online-help/'+html.escape(p.name,quote=True)+'">'+html.escape(p.stem)+'</a></li>'
s+='</ul><h2>Document Library 全部入口</h2><ul>'+''.join(librows)+'</ul><h2>Online Help 完整导航索引（605 条）</h2><input type="search" placeholder="搜索功能、文档标题或模块" aria-label="搜索文档" oninput="for(const r of document.querySelectorAll(\'tbody tr\'))r.hidden=!r.textContent.toLowerCase().includes(this.value.toLowerCase())"><table><thead><tr><th>标题</th><th>分类</th><th>来源</th><th>保存状态</th></tr></thead><tbody>'+''.join(rows)+'</tbody></table></html>'
(root/'index.html').write_text(s)
archive=Path('outputs/onezero-docs-current.zip')
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
 for p in root.rglob('*'):
  if p.is_file():z.write(p,str(p.relative_to(root.parent)))
print(archive,archive.stat().st_size)
