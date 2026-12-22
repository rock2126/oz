const list=$('#operations'), details=$('#details'), method=$('#method'), filter=$('#filter')
const badge=verb=>`<b class="verb ${verb}">${verb}</b>`
for(const m of new Set(API_OPERATIONS.map(o=>o.method)))method.add(new Option(m,m))
function description(text) {
  const blocks=text.trim().split(/\n\s*\n/)
  return blocks.map(block=>{
    const lines=block.split('\n').map(s=>s.trim())
    if(!lines[0].startsWith('|') || !lines[1]?.includes('---'))return '<p>'+escapeHTML(block)+'</p>'
    const rows=lines.filter((_,i)=>i!==1).map((line,i)=>{
      const tag=i?'td':'th'
      const cells=line.replace(/^\||\|$/g,'').split('|').map(v=>`<${tag}>${escapeHTML(v.trim())}</${tag}>`).join('')
      return '<tr>'+cells+'</tr>'
    })
    return '<table>'+rows.join('')+'</table>'
  }).join('')
}
function show(o) {
  list.querySelector('.selected')?.classList.remove('selected')
  if(!o) {
    details.textContent='未找到接口，请调整筛选条件。'
    return
  }
  document.getElementById('op-'+o.operationId)?.classList.add('selected')
  const path='/api/rest'+o.path
  details.innerHTML=`<div class="endpoint">${badge(o.method)}<code>${escapeHTML(path)}</code><button id="copy">复制</button></div>
    <h2>${escapeHTML(o.summary||o.path)}</h2>
    <div class="description">${description(o.description||'')}</div>`
  $('#copy').onclick=async function() {
    try {await navigator.clipboard.writeText(path); this.textContent='已复制'}
    catch {window.prompt('复制接口路径',path)}
    setTimeout(()=>this.textContent='复制',1500)
  }
  if(o.parameters?.length) {
    const parameters=document.createElement('section')
    parameters.innerHTML='<h3>请求参数</h3>'+o.parameters.map(param=>
      `<div class="parameter"><code>${escapeHTML(param.name)}</code>
      <small>${escapeHTML(param.in)} · ${escapeHTML(param.type||param.schema?.type||'object')}${param.required?' · 必填':''}</small>
      <p>${escapeHTML(param.description||'')}</p></div>`).join('')
    details.append(parameters)
  }
  for (const [label,data] of [['完整请求参数',o.parameters||[]],['响应与字段定义',o.responses||{}]]) {
    const panel=document.createElement('details')
    panel.open=label==='响应与字段定义'
    panel.innerHTML=`<summary>${label}</summary><pre>${escapeHTML(JSON.stringify(data,null,2))}</pre>`
    details.append(panel)
  }
}
function renderOps() {
  const term=filter.value.toLowerCase().trim().replace('/api/rest/','/')
  const ops=API_OPERATIONS.filter(o=>(!method.value||method.value===o.method) &&
    [o.method,o.path,o.summary,...o.tags].join(' ').toLowerCase().includes(term))
  $('#count').textContent=ops.length+' 个操作'
  list.innerHTML=ops.map(o=>`<a id="op-${escapeHTML(o.operationId)}" href="#${encodeURIComponent(o.operationId)}">${badge(o.method)}<span>${escapeHTML(o.path)}</span></a>`).join('')
  const selected=ops.find(o=>encodeURIComponent(o.operationId)===location.hash.slice(1))
  show(selected||ops[0])
  const active=list.querySelector('.selected')
  if(active)list.scrollTop=active.offsetTop-list.clientHeight/3
}
filter.oninput=method.onchange=()=>{
  if(location.hash)history.replaceState(null,'',location.pathname+location.search)
  renderOps()
}
window.onhashchange=()=>{
  const selected=API_OPERATIONS.find(o=>encodeURIComponent(o.operationId)===location.hash.slice(1))
  if(!selected || !document.getElementById('op-'+selected.operationId))method.value=filter.value=''
  renderOps()
  if(selected && matchMedia('(max-width:760px)').matches)details.scrollIntoView()
}
renderOps()
