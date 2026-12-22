"""Render guides and the local data files used by the documentation site."""
from datetime import datetime
from html import escape
import json

from lxml import html
import markdown
from project_paths import DOCS


def article(path, title, body, category, source=''):
    prefix = '../' if path.parent != DOCS else ''
    title = escape(title)
    link = f'<a class="source" href="{escape(source)}" rel="noreferrer" target="_blank">官方来源 ↗</a>' if source else ''
    path.write_text(f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · oneZero Docs</title>
<link rel="icon" href="{prefix}assets/logo.svg">
<link rel="stylesheet" href="{prefix}assets/site.css">
<script src="{prefix}assets/site.js" defer></script>
</head>
<body data-view="article" data-section="{escape(category)}">
<main>
<div class="crumb"><a href="{prefix}index.html">文档首页</a> / <span id="parent">{escape(category)}</span>{link}</div>
<div class="reading">
<article class="prose" lang="{'en' if source else 'zh-CN'}">{body}</article>
<aside id="toc"></aside>
</div>
</main>
</body></html>
''')


def build():
    reports = []
    for folder in (DOCS, DOCS/'rest-api', DOCS/'configuration'):
        for path in sorted(folder.glob('*.md')):
            if path.name == 'README.md':
                continue
            text = path.read_text()
            title = text.splitlines()[0].lstrip('# ')
            body = markdown.markdown(text, extensions=['tables', 'fenced_code', 'toc'])
            dest = path.with_suffix('.html')
            article(dest, title, body, '中文指南' if folder.name != 'rest-api' else 'REST API')
            reports.append(dict(title=title, file=dest.relative_to(DOCS).as_posix(),
                                text=text, category='指南与参考', kind='HTML'))

    ops = json.loads((DOCS/'rest-api/operations.json').read_text())
    (DOCS/'rest-api/api-data.js').write_text('const API_OPERATIONS = '+json.dumps(ops, ensure_ascii=False)+';')
    items = json.loads((DOCS/'offline-doc-index.json').read_text())
    latest = []
    for item in items:
        if item['category'] != 'Release Notes':
            continue
        page = html.fromstring((DOCS/item['file']).read_bytes())
        dates = page.xpath('//lightning-formatted-text/text()')
        date = datetime.strptime(dates[1], '%B %Y').strftime('%Y.%m')
        latest.append(dict(title=item['title'].removesuffix(' Release Notes'), date=date, file=item['file']))
        if len(latest) == 5:
            break
    (DOCS/'assets/latest.js').write_text('showLatest('+json.dumps(latest)+');\n')
    (DOCS/'assets/guides.js').write_text('const GUIDES = '+json.dumps(reports,ensure_ascii=False)+';')
    print(f'{len(reports)} guides, {len(ops)} operations')


if __name__ == '__main__':
    build()
