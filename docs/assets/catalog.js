const filters=$('#filters'), {q, group:category, kind}=filters.elements
const params=new URLSearchParams(location.search)
for(const [id,[name]] of Object.entries(groups))category.add(new Option(name,id))
kind.add(new Option('全部类型',''))
for(const ext of new Set(DOCUMENTS.map(x=>x.kind)))kind.add(new Option(ext,ext))
category.value=Object.hasOwn(groups,group)?group:'all'
q.value=params.get('q')||''
kind.value=params.get('kind')||''
if(kind.selectedIndex<0)kind.value=''
const size=25
let page=Math.max(1,parseInt(params.get('page'))||1),matches
function render() {
  const total=Math.max(1,Math.ceil(matches.length/size))
  page=Math.min(page,total)
  $('#results').innerHTML=matches.slice((page-1)*size,page*size).map(r=>resultRow(r)).join('')||'<p>没有匹配的内容，请更换关键词或调整筛选条件。</p>'
  $('#count').textContent=matches.length+' 项结果'
  $('#prev').disabled=page<=1
  $('#next').disabled=page>=total
  $('#current').textContent=page+' / '+total
  const state=new URLSearchParams(new FormData(filters))
  if(page>1)state.set('page',page)
  for(const k of ['q','kind'])if(!state.get(k))state.delete(k)
  try {history.replaceState(null,'','?'+state)} catch {}
}
function filter(reset=true) {
  if(reset)page=1
  markNav(category.value)
  const title=groups[category.value][0]
  $('#title').textContent=title
  document.title=title+' · oneZero Docs'
  matches=search(q.value,category.value,kind.value)
  render()
}
filters.oninput=()=>filter()
filters.onsubmit=e=>{e.preventDefault(); filter()}
$('#prev').onclick=()=>{page--;render();scrollTo(0,0)}
$('#next').onclick=()=>{page++;render();scrollTo(0,0)}
filter(false)
