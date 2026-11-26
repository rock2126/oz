from pathlib import Path
from html.parser import HTMLParser
import json,re,hashlib,html
root=Path('outputs/onezero-docs')
class Main(HTMLParser):
 def __init__(s):super().__init__();s.depth=0;s.on=False;s.skip=0;s.out=[];s.links=[]
 def handle_starttag(s,t,attrs):
  a=dict(attrs)
  if not s.on and a.get('id')=='mc-main-content':s.on=True;s.depth=1;return
  if not s.on:return
  if t not in ['img','br','hr','input','meta','link','source','wbr']:s.depth+=1
  if t in ['script','style']:s.skip+=1
  if t in ['p','div','h1','h2','h3','h4','li','tr','table','br']:s.out.append('\n')
  if t=='a' and a.get('href'):s.links.append(a['href'])
  if t=='img':s.out.append(' [图片: '+a.get('alt','')+'] ')
  if t in ['td','th']:s.out.append(' | ')
 def handle_endtag(s,t):
  if not s.on:return
  if t in ['script','style']:s.skip-=1
  if t not in ['img','br','hr','input','meta','link','source','wbr']:s.depth-=1
  if s.depth<=0:s.on=False
  if t in ['p','div','h1','h2','h3','h4','li','tr']:s.out.append('\n')
 def handle_data(s,d):
  if s.on and not s.skip:s.out.append(d)
for p in (root/'library').glob('*.html'):
 x=Main();x.feed(p.read_text());text='\n'.join(re.sub(r'\s+',' ',l).strip() for l in ''.join(x.out).splitlines());text=re.sub('\n{3,}','\n\n',text).strip()
 if text:(root/'online-help'/(p.stem+'.txt')).write_text(text)
lib=json.loads((root/'library/document-index.json').read_text());topics=json.loads((root/'online-help/topic-index.json').read_text());spec=json.loads((root/'rest-api/10.18.0-v1.39.json').read_text())
report='''# oneZero Hub REST API 与配置能力分析

核对日期：2026-11-04（Asia/Shanghai）。来源：登录后的官方 Client Portal、Online Help、Document Library，以及下载的 Swagger 2.0 规范 **10.18.0-v1.39**。本报告是文档分析，未连接实际 Hub 实例验证权限、许可证或配置生效行为。

## 当前结论

**REST API 能承担大部分 Hub 配置管理、行情与风险查询，以及部分运行时控制；现有文档还不足以确认所有 Hub UI 功能均有稳定、细分的 REST 接口。**

官方提供两层配置接口：

1. `/api/rest/settings/...`：有明确资源和字段 schema 的配置接口，是官方建议优先使用的方式。
2. `/api/rest/hub-settings`、`/api/rest/hub-settings/{SettingsID}` 及 `/api/rest/hub-settings-schema`：文档说明可读取和保存全部 Hub 管理的设置。它们要求按设置文件提交完整结构，结构不保证跨 Hub 版本稳定，需要实际 Hub 返回的 schema 才能确定具体覆盖范围。

重要证据边界：原始 `hub-settings`、`hub-settings-schema`、配置批处理 `/settings` 和 `/api/token` 写在规范的说明章节中，但未作为独立操作列入本次文件的 `paths`。因此不能仅靠 Swagger 自动生成客户端来获得这部分功能，也不能将文档宣称的“全部设置”当成当前租户已经实测的结论。

## 已保存资料与完整性

- 完整 REST 规范：191 个路径，376 个操作；GET 150、POST 77、PATCH 52、PUT 50、DELETE 47。
- Settings 标签下 259 个操作，对应 43 个可创建的资源集合（包含 Broker 范围与嵌套资源；顶层集合 33 类）。
- 已生成 43 类配置资源的 615 条字段路径说明，含嵌套字段、类型、默认值、枚举与描述；不同资源中重复出现的字段分别保留。
- 已保存 Online Help 导航索引：**605 个主题**，其中 Settings 232 个、Feature Booklets 301 个。这个数字是官方加载的导航条目数，不代表已下载 605 篇正文，也不代表站点中不存在未列入目录的页面。
- Document Library 发现 45 个文档/样例入口：14 个功能手册、REST 与 Client Gateway 规格、开发者 PDF、Data Source 文档及样例文件。
- 已保存正文：Hub Settings、Order Routing Settings、Instrument Settings、oneZero APIs；以及文档库网页索引。其余主题正文、PDF 和样例尚未全量下载。

## 配置能力对应

以下路径均以 `/api/rest` 为前缀。“需原始 schema 核对”表示没有在本次规范中确认到完整的细分资源，不能理解为该功能完全不支持 API。

| Hub 功能 | 文档中确认的 REST 通道 | 判断与边界 |
|---|---|---|
| 订单路由和 A/B Book 分配 | `/settings/order-routing-mapping`、`/settings/order-routing-profile`，对应 profiles 与 Broker 子资源 | 支持配置规则、对冲比例、数量约束、同步/异步对冲与 Warehouse 等参数。规则按顺序匹配，顺序本身属于业务配置。 |
| Gap Level/滑点与报价执行保护 | `/settings/gap-level-mapping`、`/settings/gap-level-profile`，对应 profiles 与 Broker 子资源 | 有完整资源操作及字段。 |
| Maker Pool 与 Maker Stream 规则 | `/settings/maker-pools`、`/settings/maker-stream-rules` | 配置流动性池、过滤、排序、流与品种映射等。 |
| Price Channel/定价规则 | `/settings/price-channel-rule`、`/settings/price-channel-rule/profiles` 及嵌套 settings | 有标准配置资源；相关 Taker Spread、Volume Band 等设置的精确归属仍须结合品种设置和实例 schema 核对。 |
| 风险 Skew | `/settings/skew-profile` 及 `/{profileId}/rules` | 支持 Skew 配置；另有 Portfolio Skew Positions 查询。 |
| Portfolio 与系统化对冲 | `/settings/portfolio`、`/settings/systematic-hedging-profile`、`/settings/systematic-hedge-trade-profile` 及 buckets | 配置与运行时持仓、Bucket 修改、手动触发对冲分属不同接口。 |
| 信用限额 | `/settings/credit-group`，`/credit-group/{id}/positions` | 配置 Credit Group 并查询风险持仓。Prime Broker Controls 的完整字段须原始 schema 核对。 |
| Margin Account 系统 | `/settings/margin-*` 的账户、基准利率、佣金、转换率、Margin、Risk、Swaps、Entity 与 Taker Login 资源 | 配置覆盖较细；另有账本、持仓、行情和交易接口。 |
| MarginPlus | `/settings/marginplus-*` 的账户、组、保证金、点差、Swaps、品种权限 | 同时有账户管理、订单/持仓、账本、报表与事件接口。 |
| 用户权限组 | `/settings/permission-groups` | 支持组权限配置；不应据此推断任意 Hub 用户管理操作都已提供。 |
| 品种/合成品种/Index | `/settings/index-instrument-definitions`、`/settings/symbol-display-settings`、`/core-symbol`；其他依赖 raw settings | Index 定义和展示设置有细分资源；常规品种与所有 Instrument 字段需实际 schema 核对。 |
| Maker/Taker 连接与状态 | `/maker`、`/maker/{id}`、Maker Symbols、Commands、Killswitch；`/taker`、Taker Symbols | 可以查询及部分运行时修改；完整 Adapter 启动配置需 raw settings 核对。 |
| Pricing Algo | `/pricing-algo-settings` GET/PATCH | 可读写 Algo Maker/Taker 配置数组；插件代码、SDK 开发与部署属于其他流程。 |
| Event Schedule | `/event-schedule/active`、`/event-schedule/manual` | 确认的是活动事件查询及手动激活记录管理；完整计划配置需 schema 核对。 |
| RFQ | `/rfq-request-*`、`/rfq-cancel-*`、暂停/恢复报价接口 | 支持 Taker/Portfolio RFQ 操作；RFQ UI 的全部展示与工作流不等于配置接口。 |
| 风险、报价、敞口与状态 | `/quotes`、`/multileg-quotes`、`/symbol-exposure`、`/currency-exposure`、Portfolio 多类 Positions、`/module-status` | 查询与运行时功能独立于 Settings CRUD。 |
| Common、Behavior、Hub App、Web UI、System、Scheduled Settings | 说明章节的 `/hub-settings`、`/hub-settings-schema` | 本次未确认全部细分 REST 资源；应导出实例 schema 逐项比对。 |
| Spot Rate Manager、Swap Curve Manager、Taker Order Depletion、Stream & Symbol Attributes、Hybrid Maker、Match Maker、Trade Capture、Post Trade Reporter | raw settings 入口需实例验证 | 文档目录有对应功能，但不能据目录或接口名认定完整字段覆盖。 |
| OmniPlugin、OmniGateway、MT4/MT5 Remote Server Plugin | 独立帮助及开发者文档 | 不能将 Hub 配置 API 当成 MT4/MT5 插件安装、部署和全部外部平台配置接口。 |
| Dashboards、Service Tiles、Data Source、监管报表 | 状态与查询接口覆盖部分数据；另有独立文档 | UI 布局、分析产品和报表投递是否可自动化，需要各自接口与许可证核对。 |

## 认证与接入

支持门户账号和实际 Hub REST 账号是两个服务的账号体系。本次只用门户登录读取文档；没有获取或验证 Hub REST 凭据。

文档要求在实际 Hub 的 Web UI Admin 中配置 REST 专用用户与组，组开启 `REST Access`，并根据使用场景配置权限；若要操作 Hub Settings，还需属于 `WebAdmin`。部分配置 GET 接口也允许开启 View Only Mode 的 Admin。

认证方式是 OAuth 2.0 Resource Owner Password Credentials：向 `https://<Hub Web Server>/api/token` 发送表单 `grant_type=password`、`username`、`password`、`rest_version`。随后使用 `Authorization: Bearer <access_token>`。

当前规格显示的 Hub/API 组合是 `10.18.0-v1.39`；token 中 `rest_version` 是 API 版本号（例如 `1.39`），实际应匹配目标 Hub 支持版本。文档说明 token 24 小时失效，并返回 `expires_in`；客户端应按实际返回值续取。

规范说明 REST 服务本身不原生提供 SSL，非受保护网络应使用如 STUNNEL 的加密封装。虽然 schema 的 `schemes` 同时列出 HTTPS 与 HTTP，部署时仍需确认实际 Hub TLS 终止位置与证书。

## 配置更新的正确流程

1. 查询 Hub 版本，取得 schema、权限和可用资源；先备份磁盘设置与当前生效设置。
2. GET 配置并保留 ETag。集合接口的 `appliedSettings=false`（默认）返回磁盘最新设置；`true` 返回已应用到内存的设置。
3. 局部修改使用 PATCH；PUT 会替换整个资源，未提交的字段会恢复默认值。创建使用 POST，ID 由 Hub 分配。
4. 并发修改使用 `If-Match`。资源被其他客户端改动时应处理 412，而不是直接覆盖。
5. POST 按文档要求带 `Idempotency-Key`；同一次请求重试复用同一个键。文档规定键 48 小时后过期。
6. 多项配置可使用说明章节中的 POST `/api/rest/settings` 批处理，按顺序执行，失败整体回滚；此端点未列入本次 `paths`，接入前需实例验证。
7. 保存后，动态配置可使用 POST `/api/rest/admin/command/apply-dynamic-settings` 加载应用，或文档说明的 raw settings `applyDynamic=true`。非动态配置可能需要维护窗口重启。
8. 再次 GET `appliedSettings=true` 与状态接口，验证生效。保存成功不等于所有字段已经运行生效。

订单/规则集合中 `_order` 为从零开始的顺序。涉及多条重排时，文档建议批处理按升序提交。价格、数量等 `decimal128` 字段通过 JSON 字符串传输，应保持字符串精度。

## 接入建议与尚需验证的项目

如果目标是从 CRM/管理后台统一配置 Hub，可以以 43 类细分 Settings 资源为第一阶段，配套版本检测、权限分组、ETag、幂等、配置差异审阅与生效状态验证；其余设置用原始 schema 通道逐项补齐。

要确认“Hub 里面的所有功能都能通过 API 配置”，还需要：目标 Hub URL/版本、只读 REST 账号或脱敏的 `hub-settings-schema` 与设置导出、已启用 Adapter/模块与许可证清单，并将 Online Help 的配置项逐个映射到实际 schema。当前未做任何实际 Hub 配置变更，也未调用密码修改、交易或重启操作。

## 本地文件

- `rest-api/10.18.0-v1.39.json`：官方完整规范。
- `rest-api/api-guide.md`：原始说明章节，含认证、并发、幂等、批处理、raw settings 和版本日志。
- `rest-api/operation-index.md`、`operations.json`：376 个操作的索引与完整对象。
- `rest-api/settings-field-catalog.md`、`settings-resources.json`：43 类资源及字段。
- `online-help/topic-index.json`：605 个主题的标题与原始链接。
- `library/document-index.json`：文档库入口清单。
- `library/*.html` 与 `*_files/`：通过 Chrome 保存的页面及其配套资源。
- `online-help/*.txt`：已保存帮助页面的正文提取。
'''
(root/'Hub-REST-API分析.md').write_text(report)
manifest=[]
for p in root.rglob('*'):
 if p.is_file():manifest.append({'path':str(p.relative_to(root)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
(root/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
print('Report ready; manifest files',len(manifest))
for p in (root/'online-help').glob('*.txt'):print(p.name,p.stat().st_size)
