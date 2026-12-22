from lxml import html
import json,urllib.parse,re
from project_paths import DOCS

R=DOCS;D=html.fromstring((R/'library/Hub Settings.html').read_bytes());a=D.xpath('//a[contains(@href,"Settings_Overview.htm") and text()="Hub Settings"]')[0]
roots=[{'module':a.text_content(),'url':a.get('href')} for a in a.getparent().xpath('./ul/li/a') if a.text_content() not in ('Back','Hub Settings')]
M={
'Additional Maker Adapter Settings':('原始设置','', 'OnBehalfOf、Party ID、分隔符及备用连接等，需按实例完整 schema 处理。'),
'Algo Trading':('原始设置','', 'External/TWAP Strategy Instance 等配置；不要与 Pricing Algo 现有参数更新混淆。'),
'Behavior Controls':('原始设置','', '订单/RFQ 节流、限额、告警等。'),
'Common Settings':('原始设置','', '日志、邮件、性能计数器、备份与 SNMP。'),
'Credit Limits':('细分资源覆盖部分','/settings/credit-group; /credit-group/{id}/positions','Credit Group 有细分资源；Broker/Entity 限额及映射仍需 raw schema 核对。'),
'Event Schedule':('原始设置 + 运行时','/event-schedule/active; /event-schedule/manual','已确认事件查询与手动激活管理；计划定义与绑定需 raw schema。'),
'Hub App Settings':('原始设置','','数据库、数据输出、订单生命周期、分类、监管和风险通知。'),
'Hybrid Maker Settings':('原始设置','','Hybrid Maker 的完整配置需实例 schema。'),
'Instrument Settings':('细分资源覆盖部分','/settings/index-instrument-definitions','自定义 Index 定义有资源；Assets、Instrument Definitions、Type Properties 其余字段需 raw schema。'),
'Margin Accounts Settings':('细分资源覆盖部分','/settings/margin-*; /margin-account/*','账户、保证金、风险、佣金、转换率与 Swaps 等已确认；运营告警和日终时间等需 raw schema。'),
'Maker Adapter Settings':('原始设置 + 运行时','/maker; /maker/{id}; /maker/{id}/commands/{commandId}; /maker-admin/killswitch/{commandId}','查询和运行时控制不等于完整 Adapter 配置或部署。'),
'Native Taker Adapter Settings':('原始设置 + 查询','/taker; /taker/{id}/taker-symbols','完整原生 Taker 配置需 raw schema。'),
'MarginPlus Settings':('细分资源覆盖部分','/settings/marginplus-*; /marginplus-account/*; /marginplus-account-admin/*','账户、组、Margin、Spread、Swaps、Symbol Permission 有资源；Commission/Global/Liquidity 等不可直接认定独立 CRUD 已齐全。'),
'Market Data Sentinel Settings':('原始设置','','MT4/MT5 行情使用监控和收费；文档说明是需许可证的功能。'),
'Match Maker Adapter':('原始设置','','Match Maker 连接、撮合与相应 Symbol 规则需原始设置。'),
'Order Routing Settings':('细分资源覆盖部分','/settings/order-routing-*; /settings/gap-level-*; /settings/portfolio','核心路由与 Gap Level 有 CRUD；Global、Dealer Intervention、Warehouse Preferences、CLS 等需逐项核对 raw schema。'),
'OZFIX Adjustment Trade Capture Adapter':('原始设置','','Adjustment Trade Capture 适配器的设置与部署。'),
'OZFIX Replication Trade Capture Adapter Settings':('原始设置','','Replication Trade Capture 的连接与行为设置。'),
'OZ Pricing Algorithm Maker Adapter':('参数接口 + 原始设置','/pricing-algo-settings','GET/PATCH 可更新现有算法参数；Adapter 与算法插件安装、编译、部署另行处理。'),
'OZ Pricing Algorithm Taker Adapter':('参数接口 + 原始设置','/pricing-algo-settings','同上，必须使用目标算法定义的参数名与类型。'),
'OZ Virtual Taker Adapter':('原始设置','','虚拟 Taker 配置需原始 schema。'),
'Post Trade Reporters':('原始设置','','FIX PTR/Trade Capture 的会话、连接、映射和实体等配置。'),
'Prime Broker Controls':('原始设置','','不要将 Credit Group CRUD 视为完整 Prime Broker Controls 覆盖。'),
'Scheduled Settings':('原始设置','','配置调度定义与生效计划需 raw schema。'),
'Skew Settings':('细分资源覆盖部分','/settings/skew-profile; /settings/skew-profile/{profileId}/rules','Skew Profile/规则有资源；其他全局项需实际 schema 比对。'),
'Spot Rate Manager Settings':('原始设置','','Core/Taker Stream、Pricing Models、Events 等需 raw schema。'),
'Stream & Symbol Attributes':('原始设置','','各流和品种属性需 raw schema；不能因为 Quotes API 有相同输出字段就认定可配置。'),
'Swap Curve Manager Settings':('原始设置','','RFQ Pricing、Events、Pricing Models、UI 与 Core/Taker Stream 等。'),
'Symbol Settings':('细分资源覆盖部分','/settings/maker-pools; /settings/maker-stream-rules; /settings/price-channel-rule*; /settings/symbol-display-settings','Maker Pool/Stream、Price Channel、展示等有资源；Currencies、Symbols、Sessions、Filters、Timeout、Depletion 等大量项需 raw schema。'),
'Systematic Hedge Settings':('细分资源覆盖部分 + 运行时','/settings/systematic-hedging-profile; /settings/systematic-hedge-trade-profile; /systematic-hedge-portfolio/*; /portfolio/{id}/*-systematic-hedge-module/action','Profile、Bucket 与部分控制已确认；新版本/不同 Hedge 模块字段仍需目标版本核对。'),
'Taker Adapter Settings':('原始设置 + 查询','/taker; /taker/{id}/taker-symbols','状态查询与完整 Adapter 配置分开处理。'),
'Taker Order Depletion Settings':('原始设置','','Order Depletion 的配置需 raw schema。'),
'User Permissions Settings':('细分资源覆盖部分','/settings/permission-groups','权限组有 CRUD；不应将所有用户、Montage/Blotter 配置和外部身份操作均视为已覆盖。'),
'Web UI Settings':('原始设置 + 部分用户设置','/user-settings','用户设置接口不能直接代表所有界面布局与可视化能力。'),
'Entities':('运行时/属性接口 + 原始设置','/entity; /entity/{id}; /organization; /organization/{id}','属性可写范围以 schema 为准，实体完整配置仍需比对。'),
'System':('管理命令 + 原始设置','/admin/hub-version; /admin/hub-locations; /admin/command/*','加载 license/adapter、应用动态设置、重启等为管理动作，不等于所有系统配置字段。')
}
records=json.loads((R/'download-manifest.json').read_text());toc=json.loads((R/'online-help/topic-index.json').read_text())
def key(u):return urllib.parse.unquote(urllib.parse.urlsplit(u).path)
def find(u):
 return next((r for k,r in records.items() if key(k)==key(u) and r.get('status')=='ok'),None)
md=['# Hub 全部设置模块与 REST 覆盖矩阵','','来源为官方 Hub Settings 总览的 **36 个一级模块**。以下每行均明确 API 层次；“原始设置”指文档说明的 `/api/rest/hub-settings` 及 `/api/rest/hub-settings-schema`，未连接目标 Hub 做实例验证。细分资源或运行时接口存在，不代表该模块每个 UI 字段均已覆盖。','','| Hub 一级模块 | API 层次 | 已确认接口（路径前缀 /api/rest） | 具体边界 | 官方配置文档 |','|---|---|---|---|---|']
for r in roots:
 tier,ep,note=M[r['module']];r.update(tier=tier,endpoints=ep.split('; ') if ep else [],notes=note)
 rec=find(r['url']);r['text']=rec.get('text') if rec else None
 md.append('| '+r['module']+' | '+tier+' | '+('; '.join('`'+e+'`' for e in r['endpoints']) or 'raw settings')+' | '+note+' | [官方链接]('+r['url']+') |')
md+=['','## 所有设置主题','','以下列出导航中每一篇 Settings 配置说明，不把主题数量当作 API 资源数量。路径均保留官方原始来源；正文也已单独保存供搜索。','','| 配置主题 | 官方来源 | 本地正文 |','|---|---|---|']
count=0
for e in toc:
 if '/Settings/' not in e['path']:continue
 rec=find(e['url']);count+=1
 md.append('| '+e['title'].replace('|','\\|')+' | [官方]('+e['url']+') | '+('[正文]('+rec['text'].replace('text/', 'reader/').replace('.txt', '.html')+')' if rec and rec.get('text') else '未取得')+' |')
(R/'Hub功能与API覆盖矩阵.md').write_text('\n'.join(md));(R/'hub-module-coverage.json').write_text(json.dumps(roots,ensure_ascii=False,indent=2));print('modules',len(roots),'settings topics',count,'mapped',len(M))
