const $ = selector => document.querySelector(selector)
const view = document.body.dataset.view
const root = new URL('../', document.currentScript.src)
const path = decodeURIComponent(location.pathname.slice(root.pathname.length)) || 'index.html'
const url = file => new URL(file, root).href
const escapeHTML = text => String(text).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const symbols = {
  home:'M3 10l9-7 9 7v10H3z M9 20v-7h6v7',
  rocket:'M8 16c0-6 6-14 13-13 1 7-7 13-13 13Zm1-7H5l-3 5 6-1m7 2v4l-5 3 1-6m4-8 1 1M6 18l-3 3',
  book:'M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5Q17 3 12 6v14',
  layers:'M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5',
  code:'m7 6-6 6 6 6m10-12 6 6-6 6m-3-15-4 18',
  chart:'M3 3v18h18M8 16v-5m5 5V4m5 12V8',
  db:'M4 6a8 3 0 1 0 16 0 8 3 0 1 0-16 0v12a8 3 0 0 0 16 0V6M4 12a8 3 0 0 0 16 0',
  shield:'m12 2 8 3v6q0 7-8 11-8-4-8-11V5zM8 12l3 3 5-6',
  file:'M5 2h9l5 5v15H5zM14 2v6h5M9 12h6m-6 4h5',
  sliders:'M3 6h3m4 0h11M6 4h4v4H6zM3 17h11m4 0h3m-7-2h4v4h-4z',
  grid:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
  tag:'M3 3h9l10 10-9 9L3 12ZM8 8h.2',
  arrow:'M4 12h16m-6-6 6 6-6 6', chevron:'m9 6 6 6-6 6',
  download:'M12 2v13m-5-5 5 5 5-5M3 15v6h18v-6',
  search:'M18 10.5a7.5 7.5 0 1 1-15 0 7.5 7.5 0 1 1 15 0ZM16 16l5 5',
  moon:'M20 15A9 9 0 0 1 9 3a9 9 0 1 0 11 12Z',
  sun:'M17 12a5 5 0 1 0-10 0 5 5 0 0 0 10 0ZM12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.5 1.5m13 13L20 20M4 20l1.5-1.5m13-13L20 4',
  menu:'M3 5h18M3 12h18M3 19h18', close:'m5 5 14 14M5 19 19 5',
  clock:'M21 12a9 9 0 1 1-18 0 9 9 0 1 1 18 0ZM12 7v5l3 2'
}
const icon = key => `<svg aria-hidden="true" class="icon ${key}" viewBox="0 0 24 24"><path d="${symbols[key]}"/></svg>`
const groups = {
  all:['全部文档'], hub:['Hub 产品指南','Hub Help'], data:['Data Source','Data Source'],
  regulatory:['监管报告','Regulatory'], db:['数据库','Database'], release:['发布说明','Release Notes'],
  guides:['指南与参考','指南与参考'], spec:['REST API 规范','REST API'], files:['PDF 与示例'],
  gateway:['Gateway API','Gateway API'], omni:['Omni 历史文档','Omni (legacy)'],
  legacy:['历史功能手册','Feature Booklets (legacy)'], samples:['样例与附件','PDF / Samples']
}
const groupOf = item => Object.keys(groups).find(k => groups[k][1] === item.category) || 'all'
const catalog = key => 'catalog.html?group='+key
const nav = [
  ['开始使用', ['home','文档首页','index.html'], ['rocket','快速入门','start.html'], ['book','全部文档',catalog('all')]],
  ['产品指南', ['layers','Hub 产品指南',catalog('hub')], ['chart','Data Source',catalog('data')], ['shield','监管报告',catalog('regulatory')], ['db','数据库',catalog('db')]],
  ['开发与集成', ['code','REST API 参考','api.html'], ['sliders','配置实施方案','configuration/REST配置实施方案.html'], ['grid','API 覆盖矩阵','Hub功能与API覆盖矩阵.html'], ['file','配置字段目录','rest-api/settings-field-catalog.html']],
  ['资源', ['tag','发布说明',catalog('release')], ['download','PDF 与示例',catalog('files')], ['clock','历史 API 规范',catalog('spec')]]
]
function markNav(group) {
  const current = view === 'catalog' ? catalog(group) : path
  const api = view==='api' || path.startsWith('rest-api/') || group==='spec'
  for (const a of document.querySelectorAll('.side a')) {
    a.classList.toggle('active',a.dataset.path===current || (path.startsWith('reader/') && a.dataset.path===catalog(group)))
  }
  for (const a of document.querySelectorAll('.tabs a')) a.classList.toggle('active',a.dataset.tab===(api?'api':group==='release'?'release':'docs'))
}
const sidebar = nav.map(([title,...items])=>`<section><h3>${title}</h3>${items.map(([key,name,file])=>
  `<a data-path="${file}" href="${url(file)}">${icon(key)}${name}</a>`).join('')}</section>`).join('')
document.body.insertAdjacentHTML('afterbegin',`
  <header class="bar"><div class="bar-inner">
    <button id="menu" aria-label="打开目录" aria-expanded="false">${icon('menu')}</button>
    <a class="brand" href="${url('index.html')}"><img alt="" src="${url('assets/logo.svg')}">oneZero<span>Docs</span></a>
    <nav class="tabs"><a data-tab="docs" href="${url('index.html')}">文档</a><a data-tab="api" href="${url('api.html')}">API 参考</a><a data-tab="release" href="${url(catalog('release'))}">发布说明</a></nav>
    <button id="find" aria-label="全站搜索">${icon('search')}<span>搜索文档…</span><kbd>${/Mac/.test(navigator.platform)?'⌘':'Ctrl'} K</kbd></button>
    <button id="theme" aria-label="切换深浅色"></button>
  </div></header>
  <div id="veil" hidden></div><nav class="side" aria-label="文档目录">${sidebar}</nav>
  <dialog aria-label="全站搜索">
    <div class="query">${icon('search')}<input type="search" id="term" autofocus placeholder="搜索文档标题与正文…" aria-label="全站关键词">
    <button id="dismiss" aria-label="关闭搜索">${icon('close')}</button></div>
    <div id="hits"></div>
  </dialog>`)
document.querySelectorAll('[data-icon]').forEach(e=>e.outerHTML=icon(e.dataset.icon))
document.querySelectorAll('.lines:not(.releases) a').forEach(a=>a.innerHTML=icon('file')+a.innerHTML+icon('chevron'))
function showLatest(items) {
  $('#latest').innerHTML=items.map(x=>`<a href="${url(x.file)}">${icon('tag')}${escapeHTML(x.title)}<time>${x.date}</time></a>`).join('')
}
const section = document.body.dataset.section
const group = view==='catalog' ? new URLSearchParams(location.search).get('group') || 'all' : groupOf({category:section})
markNav(group)
function theme(dark) {
  document.documentElement.classList.toggle('dark',dark)
  $('#theme').innerHTML=icon(dark?'sun':'moon')
  try { localStorage.setItem('oz-theme',dark?'dark':'light') } catch {}
}
let dark = false
try { dark=localStorage.getItem('oz-theme')==='dark' } catch {}
theme(dark)
$('#theme').onclick=()=>theme(!document.documentElement.classList.contains('dark'))
function menu(open) {
  document.body.classList.toggle('open',open)
  $('#menu').setAttribute('aria-expanded',open)
  $('#veil').hidden=!open
}
$('#menu').onclick=()=>menu($('#veil').hidden)
$('#veil').onclick=()=>menu(false)
if (view==='article') {
  const parent = path.startsWith('reader/') ? group : 'guides'
  $('#parent').innerHTML=`<a href="${url(catalog(parent))}">${groups[parent][0]}</a>`
  const headings=[...document.querySelectorAll('.prose h2,.prose h3,.prose .dropDownHead,.prose .MCDropDownHead')].filter(h=>h.textContent.trim())
  if(headings.length) {
    $('#toc').innerHTML='<strong>本页目录</strong>'
    headings.forEach((h,i)=>{
      if(!h.id) h.id='topic-'+i
      const a=document.createElement('a')
      a.href='#'+encodeURIComponent(h.id)
      a.textContent=h.textContent.trim()
      $('#toc').append(a)
    })
    if(location.hash) document.getElementById(decodeURIComponent(location.hash.slice(1)))?.scrollIntoView()
  } else $('#toc').remove()
}
const aliases={对冲:'hedge',订单路由:'order routing',滑点:'gap level',流动性:'maker',保证金:'margin',掉期:'swap',权限:'permission',交易品种:'symbol',报价:'quote',信用:'credit',敞口:'exposure',监管:'regulatory',发布说明:'release notes'}
let index
function search(query='',category='all',kind='') {
  index ??= [...GUIDES,...DOCUMENTS].map(item=>({...item,heading:item.title.toLowerCase(),body:item.text.toLowerCase()}))
  const q=query.trim().toLowerCase()
  const terms=aliases[q]?[q,aliases[q]]:[q]
  const result=[]
  for(const item of index) {
    if (category==='files' ? !['PDF','CSV','XLSX'].includes(item.kind) : category!=='all' && groups[category]?.[1]!==item.category) continue
    if(kind && item.kind!==kind) continue
    let pos=-1
    const rank=!q ? 0 : terms.includes(item.heading) ? 0 : terms.some(t=>item.heading.includes(t)) ? 1 :
      terms.some(t=>item.category.toLowerCase().includes(t)) ? 2 : terms.some(t=>(pos=item.body.indexOf(t))>=0) ? 3 : 4
    if(rank<4) result.push({item,rank,pos})
  }
  return result.sort((a,b)=>a.rank-b.rank)
}
function resultRow({item:x,pos},brief=false) {
  const meta=groups[groupOf(x)][0]
  const snippet=pos<0||brief?'':`<small>…${escapeHTML(x.text.slice(Math.max(0,pos-35),pos+90))}…</small>`
  return `<a class="result" href="${url(x.file)}">${icon('file')}<span>${escapeHTML(x.title)}<small>${meta} · ${x.kind}</small>${snippet}</span>${icon('chevron')}</a>`
}
const dialog=$('dialog'), term=$('#term'), hits=$('#hits')
let loading
function load(src) {
  return new Promise((resolve,reject)=>{
    const s=document.createElement('script')
    s.src=url(src)
    s.onload=resolve
    s.onerror=reject
    document.head.append(s)
  })
}
function displayHits() {
  const items=search(term.value)
  hits.innerHTML=items.slice(0,9).map(r=>resultRow(r,true)).join('')+
    (items.length?`<a class="see-all" href="${url('catalog.html?q='+encodeURIComponent(term.value))}">查看全部 ${items.length} 条结果 →</a>`:'<p>没有匹配的文档，请尝试其他关键词。</p>')
}
$('#find').onclick=async()=>{
  menu(false)
  dialog.showModal()
  term.select()
  hits.textContent='加载文档索引…'
  try {
    if(view!=='catalog') {
      loading ??= Promise.all([load('assets/guides.js'),load('search-data.js')])
      await loading
    }
    displayHits()
  } catch { hits.textContent='索引加载失败，请刷新后重试。' }
}
$('#dismiss').onclick=()=>dialog.close()
dialog.onclick=e=>{if(e.target===dialog)dialog.close()}
term.oninput=()=>{if(typeof DOCUMENTS!=='undefined' && typeof GUIDES!=='undefined')displayHits()}
document.addEventListener('keydown',e=>{
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k') {
    e.preventDefault()
    if(!dialog.open)$('#find').click()
  }
  if(e.key==='Escape')menu(false)
  if(!dialog.open)return
  const links=[...hits.querySelectorAll('a')]
  if(e.key==='Enter'&&e.target===term)links[0]?.click()
  if(['ArrowDown','ArrowUp'].includes(e.key)) {
    e.preventDefault()
    const next=links.indexOf(document.activeElement)+(e.key==='ArrowDown'?1:-1)
    ;(links[next]||term).focus()
  }
})
