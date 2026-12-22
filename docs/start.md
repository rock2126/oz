# 快速入门

oneZero Hub 连接流动性提供方（Maker）与交易接收方（Taker）。从一个交易品种出发，可以沿着报价、路由和成交的顺序理解 Hub 配置。

## 了解 Hub 的配置流程

1. 阅读 [Hub 设置概览](reader/3166799051c7ce.html)，熟悉设置页面的导航与变更管理。
2. 打开 [交易品种配置入门](reader/47e9ca6cec172f.html)，了解 Symbol、Maker 和 Taker 的关联。
3. 查看 [Maker Pools](reader/dc1ecec299dc18.html)，了解如何对流动性来源分组。
4. 查阅 [订单路由设置](reader/e6d2b600bb2a66.html)，了解订单如何分配给不同的执行方式。

## 接入 REST API

先在 [认证指南](rest-api/api-guide.html#authentication) 核对用户权限和版本，再进入 [接口参考](api.html) 查询方法、路径、请求参数与响应。本站展示接口定义，不会向 Hub 发送请求。

[中文配置方案](configuration/REST配置实施方案.html) 按依赖顺序列出配置步骤和验收方法。配套资料包括 [业务输入示例](configuration/business-inputs.example.json) 和 [请求模板](configuration/request-templates.json)。

## 确认版本

本站资料采集于 2026 年 11 月 4 日。收录的 Hub 发布说明到 10.19.0，REST 规范到 10.18.0-v1.39。对接前请核对实际 Hub 版本、许可证与账户权限。

- [查看发布说明](catalog.html?group=release)
- [查找历史 REST 规范](catalog.html?group=spec)
- [查看收录范围和缺失条目](抓取完整性与失效链接.html)
