# oneZero 文档中心

直接打开 [文档首页](docs/index.html) 或 [快速入门](docs/start.html)。按下 ⌘ K 或 Ctrl K 搜索标题与正文。[API 参考](docs/api.html) 支持按方法、路径和标签查询，并可复制接口路径。阅读已有页面无需安装依赖。

资料快照日期为 2026-11-04。中文指南和接口分析基于已保存的资料，产品帮助和发布说明保留英文原文。站点不会调用 Hub。

## 目录与发布范围

| 目录 | 用途 |
| --- | --- |
| `docs/` | 站点源码、阅读页、搜索数据、原始文档、采集记录和校验清单 |
| `scripts/` | 采集、离线转换、Markdown 渲染、校验和打包工具 |
| `dist/site/` | 构建后可独立运行的静态网站，含页面、插图、索引和可下载资料 |
| `dist/onezero-docs.zip` | 完整离线归档，包含原始资料和采集记录 |

线上站点公开提供文档、搜索索引和下载文件。发布前确认资料可公开分享，只部署 `dist/site/` 中的站点文件。构建产物不纳入 Git。

## 本地构建

在仓库根目录使用 Python 3.12 建立虚拟环境。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r scripts/requirements.txt
```

以下命令使用仓库中的现有资料，不需要登录门户。

```sh
.venv/bin/python scripts/build_offline.py
.venv/bin/python scripts/build_catalog.py
.venv/bin/python scripts/verify_and_package.py
.venv/bin/python -m http.server 8712 --bind 127.0.0.1 --directory dist/site
```

打开 [本地预览](http://127.0.0.1:8712/)。构建会重新生成阅读页、索引、校验清单、整个 `dist/site/` 与压缩包。

- 修改首页、目录页和 API 页时，编辑 `docs/index.html`、`docs/catalog.html`、`docs/api.html` 及 `docs/assets/` 内的样式与交互脚本。
- 修改指南时编辑对应的 Markdown 文件，再运行 `build_catalog.py`。它会生成指南 HTML、`assets/guides.js`、`assets/latest.js` 和接口数据。
- 修改阅读页模板时编辑 `scripts/build_catalog.py` 的 `article` 函数，然后完整构建。阅读页文件名用于文档之间的交叉引用。
- 单独运行 `scripts/render_pdf_samples.py` 生成 PDF 预览时需要 Poppler 的 `pdftoppm`。

## Cloudflare 部署

[docs.vtstrade.com](https://docs.vtstrade.com/) 由 Cloudflare 账户 `cv` 下的 Worker `onezero-docs` 提供服务。项目使用 `cf` 和 Node.js 24。构建完 `dist/site/` 后执行以下命令。先确认当前账户和域名归属一致。

```sh
cf auth whoami
cf zones list --name vtstrade.com
node scripts/build_worker.mjs
cf deploy --prebuilt --dry-run
cf deploy --prebuilt
```

Worker 将 HTTP 请求重定向到 HTTPS，并将根路径映射到首页。站点无需登录，响应中的 `X-Robots-Tag` 用于提示搜索引擎不要索引页面。

## 许可证

本项目的原创代码和原创文档采用 [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)，SPDX 标识为 `LicenseRef-MITNC-1.0`。

oneZero 和其他第三方的文档、API 规范、图片及示例等资料沿用各自的授权条款，具体范围见 [NOTICE](NOTICE)。
