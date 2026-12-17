const el=id=>document.getElementById(id),my=document.documentElement.lang==='my',cards=[...el('schools').children]
const norm=s=>s.toLowerCase().replace(/[’']/g,'').replace(/[-·]/g,' ')
function filterUK(){
 let n=0
 const words=norm(el('q').value.trim()).split(/\s+/),sort=el('sort').value
 const order=[...cards].sort((a,b)=> (sort==='name'?0:+a.dataset[sort]-b.dataset[sort])||a.querySelector('h3').textContent.localeCompare(b.querySelector('h3').textContent,'en'))
 for(const card of order){
  let d=card.dataset, level=el('level').value,subject=el('subject').value
  let routes=Object.entries(JSON.parse(d.routes)).some(([k,s])=>(!level||level===k)&&(!subject||s.includes(subject)))
  card.hidden=!routes||(!el('show').checked&&d.state==='revoked')||['nation','focus'].some(k=>el(k).value&&el(k).value!==d[k])||!words.every(w=>norm(d.search).includes(w))
  if(!card.hidden)n++
  el('schools').append(card)
 }
 el('count').textContent=n+(my?' / ၂၇':' of 27')
 el('empty').hidden=n>0
}
const chosen=()=>cards.filter(c=>c.querySelector('.pick').checked)
function sync(){
 const n=chosen().length
 for(const p of document.querySelectorAll('#schools .pick'))p.disabled=!p.checked&&n>=3
 el('compare').textContent=(my?'နှိုင်းယှဉ်ရန်':'Compare')+' ('+n+'/3)'
 el('compare').disabled=n<2
}
el('filters').oninput=filterUK
el('filters').onsubmit=e=>e.preventDefault()
el('show').onchange=filterUK
el('schools').onchange=sync
el('clear').onclick=()=>{el('filters').reset();el('show').checked=false;for(const p of document.querySelectorAll('.pick'))p.checked=false;sync();filterUK()}
const dialog=document.querySelector('dialog')
el('compare').onclick=()=>{
 el('comparison').replaceChildren(...chosen().map(c=>{
  let v=c.cloneNode(true);v.hidden=false;v.querySelector('label').remove()
  const x=document.createElement('p');x.className='extra';x.textContent=c.dataset.note
  v.querySelector('.actions').before(x)
  return v
 }))
 dialog.showModal()
}
el('close').onclick=()=>dialog.close()
sync();filterUK()
