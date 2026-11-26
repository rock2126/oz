from pathlib import Path
import json,sys
R=Path('outputs/onezero-docs');D=R/'configuration';spec=json.loads((R/'rest-api/10.18.0-v1.39.json').read_text())
inputs={
 'hub_origin':None,'hub_version':None,'rest_version':None,'environment':None,
 'maker':{'adapter':None,'entity_id':None,'stream_id':None,'lp_symbol':None,'connection_parameters_source':None},
 'instrument':{'core_symbol':None,'asset':None,'instrument':None,'symbol_group_path':None,'price_precision':None,'contract_size':None,'minimum_order_quantity':None,'quantity_step':None,'session_profile':None},
 'taker':{'platform':None,'server':None,'entity_id':None,'connection_id':None,'login_filter':None,'group_filter':None,'stream_id':None,'price_channel_id':None,'taker_symbol':None},
 'routing':{'mode':None,'broker_trader_name':None,'portfolio_name':None,'portfolio_reference_currency':None,'hedge_percentage_if_applicable':None,'unmatched_order_policy':None},
 'pricing':{'markup_type':None,'bid_markup':None,'ask_markup':None,'max_spread':None},
 'risk':{'credit_group':None,'nop_limit':None,'dsl_limit':None,'warehouse_limit':None,'gap_level_profile':None,'order_rate_limit':None,'quote_timeout':None},
 'operations':{'existing_active_profiles':None,'dynamic_fields_verified':None,'restart_window_if_needed':None,'acceptance_criteria':None}}
(D/'business-inputs.example.json').write_text(json.dumps(inputs,ensure_ascii=False,indent=2))
T=[
 {'name':'01 Maker Pool','method':'POST','path':'/settings/maker-pools','purpose':'单一 Maker 的参数结构示例；不是生产聚合策略的选择。','body':{'name':'<POOL_NAME>','additionalHedgeSymbolsGroupPathFilter':'<SYMBOL_GROUP_PATH>','type':'FAILOVER','aggregationPriority':'MAKER_PRIORITY','makerIds':[{'entityId':'<MAKER_ENTITY_ID>','makerId':'<MAKER_STREAM_ID>'}]}},
 {'name':'02 Maker Symbol Mapping','method':'POST','path':'/settings/maker-stream-rules','purpose':'把真实 LP Symbol 映射至已存在的 Core Symbol；Session 必须已配置。','body':{'makerStreamId':'<MAKER_STREAM_ID>','coreSymbol':'<CORE_SYMBOL>','symbolGroupPath':'<SYMBOL_GROUP_PATH>','makerSymbol':'<LP_SYMBOL>','sessionProfileName':'<SESSION_PROFILE_NAME>'}},
 {'name':'03 Price Channel Rule','method':'POST','path':'/settings/price-channel-rule/profiles/{profileId}/settings','path_parameters':{'profileId':'<VERIFIED_ACTIVE_PRICE_CHANNEL_PROFILE_ID>'},'purpose':'向已核对的活动 Profile 新增规则；Taker Stream 至 Price Channel 的绑定需另在原始设置中验证。','body':{'instrument':'<INSTRUMENT_FILTER>','asset':'<ASSET_FILTER>','coreSymbol':'<CORE_SYMBOL>','symbolGroupPath':'<SYMBOL_GROUP_PATH>','priceChannelId':'<PRICE_CHANNEL_ID>','makerPoolName':'<POOL_NAME>','feedToTakers':True,'bidSpreadPoints':'<BID_MARKUP_DECIMAL_STRING>','askSpreadPoints':'<ASK_MARKUP_DECIMAL_STRING>'}},
 {'name':'04 Portfolio','method':'POST','path':'/settings/portfolio','purpose':'如现有 Portfolio 已符合要求，应引用现有对象而不是重复创建。','body':{'portfolioName':'<PORTFOLIO_NAME>','referenceCurrency':'<REFERENCE_CURRENCY>','defaultPortfolio':False}},
 {'name':'05 Routing Profile','method':'POST','path':'/settings/order-routing-profile','purpose':'仅用于 UAT 单一测试链路的同步对冲参数结构示例。仓储比例、限额和 fallback 应依据业务要求另外配置。','body':{'profileName':'<ROUTING_PROFILE_NAME>','brokerTraderName':'<BROKER_TRADER_NAME>','orderRoutingMode':'SYNC_HEDGE','synchronousHedgeTradeMakerPool':'<POOL_NAME>'}},
 {'name':'06 Routing Mapping','method':'POST','path':'/settings/order-routing-mapping','purpose':'限定具体 Taker、测试用户、品种和 Symbol Group；实际规则顺序须与现有配置比较后设置。','body':{'orderRoutingProfileName':'<ROUTING_PROFILE_NAME>','takerEntityIds':['<TAKER_ENTITY_ID>'],'takerConnectionIdFilter':'<TAKER_CONNECTION_ID>','takerLoginFilter':'<TEST_LOGIN_FILTER>','takerGroupFilter':'<TEST_GROUP_FILTER>','coreSymbolStreamType':'MARKET_DATA','coreSymbolFilter':'<CORE_SYMBOL>','symbolGroupFilter':'<SYMBOL_GROUP_PATH>','portfolioName':'<PORTFOLIO_NAME>'}}
]
for t in T:
 schema=next(p['schema'] for p in spec['paths'][t['path']]['post']['parameters'] if p.get('in')=='body')
 missing=set(schema.get('required',[]))-set(t['body']);extra=set(t['body'])-set(schema.get('properties',{}))
 assert not missing,(t['name'],missing)
 assert not extra,(t['name'],extra)
 for k,v in t['body'].items():
  prop=schema['properties'][k]
  if prop.get('enum'):assert v in prop['enum'],(k,v)
 t['headers']={'Authorization':'Bearer <HUB_ACCESS_TOKEN>','Content-Type':'application/json','Idempotency-Key':'<UNIQUE_KEY_FOR_THIS_CHANGE>'}
package={'basis':'Official Swagger 10.18.0-v1.39; not tested against a live Hub','status':'Unresolved placeholders; proposals only','base_path':'/api/rest','templates':T}
(D/'request-templates.json').write_text(json.dumps(package,ensure_ascii=False,indent=2))
text='''# 通过 REST API 配置 oneZero Hub：实施方案

依据：已抓取的官方 10.18.0-v1.39 规范、Hub Settings 说明及 10.19 发布说明。尚未连接实际 Hub。本方案把配置依赖、真实接口与验收条件对应起来；具体 LP、MT4/MT5、品种、路由和限额仍待业务输入。

## 抓取是否完成

可访问范围已完成：原始 Hub 索引 605/605；各帮助系统正式目录共 1013/1014 个主题成功，另有正文链接指向的页面；合计 1027 个 HTML 文档、105 篇发布说明、64 份 PDF、55 个公开 REST 规范版本。唯一未取得的正式目录正文位于 Data Source，原站返回 404。旧路径、备用域名与附属资源的失败另有清单，不能说服务器所有文件 100% 都已取得。详见 [完整性清单](../抓取完整性与失效链接.html)。

## 先定义“配置好”的业务结果

最小验收链路是：LP 的报价进入 Maker，映射为正确 Core Symbol，经 Maker Pool 与 Price Channel 定价，由正确的 Taker Stream 送往 MT4/MT5；测试订单匹配预期路由，成交、持仓、费用和成交回报一致。

先在 UAT 用一个 LP、一个 Taker、一个测试登录和一个品种验证这条链路，再扩展到多 LP、客户分组、更多品种与风险策略。文中的同步对冲是测试链路示例；生产采用 STP、Warehouse 或混合比例取决于你的业务要求。

配置依赖顺序：

`Maker/LP 连接 → Assets/Instrument/Core Symbol/Session → Maker Stream Rules → Maker Pool → Price Channel → Taker Stream/Omni → Portfolio/路由与 Gap Level → 信用/风险与对冲 → 生效验证`

其中 Maker、Taker、品种和 Session 的完整结构要通过目标 Hub 的原始 schema 确认，不能从 REST 返回的状态对象反推可写字段。

## 1. 认证、版本与现状导出

使用实际 Hub 的 REST 账号。Hub 内专用组启用 `REST Access`；操作 Settings 需要适当的 WebAdmin 权限。支持门户账号不是 Hub REST 账号。

```http
POST https://<HUB_ORIGIN>/api/token
Content-Type: application/x-www-form-urlencoded

grant_type=password&username=<HUB_REST_USER>&password=<HUB_REST_PASSWORD>&rest_version=<TARGET_REST_VERSION>
```

随后所有业务请求带 `Authorization: Bearer <access_token>`。按返回的 `expires_in` 管理续期。

| 请求 | 用途 |
|---|---|
| `GET /api/rest/admin/hub-version` | 确定实际 Hub 版本，不以门户文档版本代替 |
| `GET /api/rest/module-status` | 已加载 Maker、Taker 等模块的运行状态 |
| `GET /api/rest/maker`、`GET /api/rest/taker`、`GET /api/rest/entity`、`GET /api/rest/core-symbol` | 发现真实 Entity、Adapter/Stream 和品种标识 |
| `GET /api/rest/hub-settings-schema` | 导出目标 Hub 的完整配置 schema（说明章节中的接口） |
| `GET /api/rest/hub-settings` | 备份所有原始设置文件及 ETag（说明章节中的接口） |
| `GET /api/rest/settings/<resource>?appliedSettings=false` | 读取该资源的磁盘设置 |
| `GET /api/rest/settings/<resource>?appliedSettings=true` | 读取该资源已应用的内存设置 |

原始 `hub-settings`、schema 和批处理接口有官方说明，但不在当前 Swagger 的 `paths` 清单中；先在目标实例以只读方式确认接口、响应和权限，再纳入自动化。

Hub 10.19 发布说明已存在，但公开 REST 列表首项仍是 10.18.0-v1.39。若实际是 10.19，需要相应规范或运行时 schema；不要给新字段猜路径。

## 2. 逐项建立配置链路

| 阶段 | 要配置的内容 | REST 通道 | 验收条件 |
|---|---|---|---|
| LP/Maker | 正确 Adapter、报价/交易连接、Session、Entity、启用的流 | 原始 `hub-settings/{SettingsID}`；运行态用 `/maker` 和 Maker Symbols 查询 | 连接成功、收到可交易报价、LP Symbol 可识别 |
| 品种 | Asset、Instrument、Core Symbol、精度、数量单位、合约、步长、交易日历和 Session | 普通品种用目标实例 raw schema；自定义 Index 可用 `/settings/index-instrument-definitions` | LP、Hub、MT4/MT5 的价格与数量单位一致 |
| Maker 品种映射 | Maker Stream ID、Core Symbol、LP Symbol、Session | `/settings/maker-stream-rules` | 正确映射，报价未因日期、Session 或过滤规则被禁用 |
| 流动性池 | LP 列表、优先级、聚合类型、允许的流动性类型 | `/settings/maker-pools` | 目标品种确实订阅到预期 LP；不混入未批准的报价流 |
| 客户定价 | 活动 Profile、Price Channel ID、Maker Pool、点差及价格报告方式 | `/settings/price-channel-rule` 或 Profile 下的 settings 资源 | 正确 channel 匹配到正确池；bid/ask、markup 和报价层级符合要求 |
| Taker/Omni | Taker Adapter、Taker Stream 至 Price Channel 绑定、MT4/MT5 品种映射、组/状态/颜色传递 | 原始设置 + Omni 外部服务器配置；查询用 `/taker` 与 Taker Symbols | 指定 MT4/MT5 登录收到指定定价流，服务器端品种与数量规则一致 |
| Portfolio 与订单路由 | Portfolio、Routing Profile、Taker/Login/Group/Symbol Mapping、规则顺序 | `/settings/portfolio`、`/settings/order-routing-profile`、`/settings/order-routing-mapping` | 测试订单命中指定规则，进入预期 Portfolio 并按预期成交 |
| 执行保护 | Gap Level Profile/Mapping、订单大小、Session、超时与拒单等 | `/settings/gap-level-*` + 目标 raw schema | 过期报价、超限、错 Session、无 LP 等场景表现符合业务要求 |
| 信用与风险 | Credit Group、实体限额、NOP/DSL、Warehouse 上限、风险告警 | `/settings/credit-group` + raw schema | 配置的限额确实约束目标 Entity/Portfolio；不能只验证配置页保存成功 |
| 后续策略 | Skew、Systematic Hedge、Margin/MarginPlus、Swaps/Commission、报表/PTR | 各 `/settings/...` 资源与 raw schema | 逐模块扩展，不把“能读取状态”当成“全部参数可写” |

LP Adapter 二进制、许可证、网络连通和 MT4/MT5 Omni 安装需要先准备好。`load-new-adapter-dlls` 是加载 Hub 指定目录已有文件的管理命令，不能替代插件上传、安装或外部平台部署。

## 3. 请求模板应如何填写

已生成 [六类参数模板](request-templates.json) 和 [业务输入表](business-inputs.example.json)。模板包含当前 schema 的必填字段，保留未解析的业务占位符，尚未发送。

| 模板 | 特别需要注意的字段 |
|---|---|
| Maker Pool | `makerIds[].makerId` 是实际 Maker Stream ID；`entityId` 应来自真实 Entity。`name`、`additionalHedgeSymbolsGroupPathFilter`、`makerIds` 是该版本必填字段 |
| Maker Stream Rules | Core Symbol 与 LP Symbol 可以不同；这里完成映射，不通过改 LP 报价文本解决 |
| Price Channel Rule | 必填 `instrument`、`asset`、`symbolGroupPath`、`makerPoolName`；Profile ID 必须是目标活动配置，不是任意新建对象 |
| Portfolio | 必填 `portfolioName`、`referenceCurrency`；已有符合要求的对象直接引用 |
| Routing Profile | `profileName` 和 **`brokerTraderName` 都是必填字段**；示例为 `SYNC_HEDGE`，不能漏掉交易者归属 |
| Routing Mapping | 必填 `orderRoutingProfileName`、`symbolGroupFilter`、`portfolioName`；限定测试 Taker/Login/Symbol，不应直接把示例通配条件变成生产全局规则 |

注意两个容易出错的地方：

- Price Channel Rule 绑定 Maker Pool，Taker Stream 还要绑定这个 Price Channel。只创建池和点差规则，不会自动完成 MT4/MT5 接入。
- 只设置 `SYNC_HEDGE`，不能单凭这个字段断言所有数量都 100% 外部对冲。文档指出数量步长、其他规则和限制可能影响实际执行。需要核对仓储 fallback、实际分量和成交结果。

## 4. 更新、批处理与规则顺序

修改既有对象优先 PATCH，带最新 ETag 的 `If-Match`；PUT 会替换整个对象，并可能把未提交字段恢复默认值。价格和数量等 `decimal128` 字段使用 JSON 字符串。

```http
PATCH /api/rest/settings/order-routing-profile/<RESOURCE_ID>
Authorization: Bearer <HUB_ACCESS_TOKEN>
Content-Type: application/json
If-Match: <ETAG_FROM_LATEST_GET>

{"synchronousHedgeTradeMakerPool":"<VERIFIED_POOL_NAME>"}
```

创建对象用 POST，Hub 分配 ID；POST 带唯一 `Idempotency-Key`，同一变更重试复用同一个键。不要因为请求超时就用新键重复创建。记录返回 ID 与对象名称，以免重跑部署时生成重复规则。

订单映射和价格规则按顺序匹配，窄条件在前，广条件在后。对支持有序集合的资源，`_order` 从 0 开始。变更前读取现有顺序，不盲目把新规则插到第 0 行。

官方说明中的批处理 `POST /api/rest/settings` 可在一个事务中执行多项配置，任一子请求失败整体回滚。子请求按顺序执行；重排按升序提交。此事务覆盖批次配置写入，不能据此推断后续 Hub 重启、外部 Omni 设置或已经执行的交易也会回滚。

## 5. 保存与生效是两个阶段

细分资源 POST/PATCH 成功后，应先读磁盘版本确认变更，再按目标版本的动态字段规则决定如何生效。

```http
POST /api/rest/admin/command/apply-dynamic-settings
Authorization: Bearer <HUB_ACCESS_TOKEN>
Idempotency-Key: <UNIQUE_KEY_FOR_THIS_APPLY>
```

原始文件也可以通过 `PUT /api/rest/hub-settings/{SettingsID}?applyDynamic=true` 保存并应用动态部分，但必须提交该设置文件的完整结构，不能只提交一个改动字段。

动态字段可以实时应用；非动态项、含非动态字段的新规则/新对象等可能需要 Hub 重启。重启应属于另行安排的维护步骤；不能把 `apply-dynamic-settings` 的成功响应解释为所有新配置已经生效。

生效后重新 GET `appliedSettings=true`，与期望的配置逐字段比较，并检查 Maker/Taker、行情、订单与 Portfolio 的运行结果。

## 6. 验收“配置好”的标准

1. Maker 与 Taker 连接和相关品种状态正确。
2. LP 原始报价、Hub 池内报价、Taker 端报价的差异符合 markup/精度规则；先排除倍数和单位错误。
3. 指定测试登录、组、品种只命中预期 Mapping，未匹配订单的行为也符合约定。
4. 在 UAT 分别验证正常报价、无报价、断线、过期报价、Session 外、数量步长和超限场景。
5. 成交数量、价格、外部对冲/仓储分量、Portfolio 变动、费用与 PTR/Omni 回报一致。
6. 磁盘设置和已应用设置都与计划一致，重连或必要的维护重启后仍能恢复。

回退应针对本次触及的资源：重新取得最新对象和 ETag，恢复变更前字段；新建对象需先核对引用再按相反依赖顺序撤回。不要把旧备份直接覆盖其他管理员之后的修改。

## 当前还需要你提供什么

Hub 地址与版本；LP 与 Adapter/Stream；MT4/MT5 服务器及测试登录/组；品种和数量单位；定价方式；STP/Warehouse/混合路由策略；信用和风险限额。可以先填业务输入表中已有字段，账号密码不需要写进表里。

拿到实际 Hub 的只读 schema 和现有设置后，下一步才是生成针对你们实例的差异清单、补全模板与验收方案。现阶段不需要修改密码。

## 依据

- [官方认证与 Settings 说明](../rest-api/api-guide.html)
- [官方当前 Swagger](../rest-api/10.18.0-v1.39.json)
- [Maker Stream Rules](../reader/6f899cda590561.html)
- [Market Data Price Channel Rules](../reader/b623873fa12295.html)
- [Order Routing Mappings](../reader/d160aa8be216c1.html)
- [Order Routing Profiles](../reader/0daf6f2205949e.html)
- [36 模块覆盖矩阵](../Hub功能与API覆盖矩阵.html)
'''
(D/'REST配置实施方案.md').write_text(text)
sys.path.insert(0,'work/python-libs');import markdown
style='body{font:16px/1.7 system-ui;max-width:1200px;margin:35px auto;padding:0 24px;color:#203c50}h1,h2,h3{line-height:1.3}table{border-collapse:collapse;display:block;overflow:auto}td,th{border:1px solid #ccdce6;padding:9px;text-align:left;vertical-align:top}th{background:#edf4f8}a{color:#12659e}pre{white-space:pre-wrap;background:#edf4f8;padding:18px}'
(D/'REST配置实施方案.html').write_text('<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>REST 配置 oneZero Hub 实施方案</title><style>'+style+'</style><a href="../index.html">← 文档索引</a>'+markdown.markdown(text,extensions=['tables','fenced_code'])+'</html>')
print('Created implementation plan and 6 template structures; all template keys and required fields checked against official POST schemas.')
