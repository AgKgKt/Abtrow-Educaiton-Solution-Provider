const el=id=>document.getElementById(id),my=document.documentElement.lang==='my',cards=[...el('schools').children]
const norm=s=>s.toLowerCase().replace(/[’']/g,'').replace(/[-·]/g,' ')
const num=n=>my?String(n).replace(/\d/g,d=>'၀၁၂၃၄၅၆၇၈၉'[d]):String(n)
const total=cards.length
function filterAB(){
 let n=0
 const words=norm(el('q').value.trim()).split(/\s+/).filter(Boolean)
 const order=[...cards].sort((a,b)=>a.querySelector('h3').textContent.localeCompare(b.querySelector('h3').textContent,'en'))
 for(const card of order){
  const d=card.dataset,level=el('level').value,subject=el('subject').value
  const routes=Object.entries(JSON.parse(d.routes)).some(([k,s])=>(!level||level===k)&&(!subject||s.includes(subject)))
  card.hidden=!routes||(el('nation').value&&d.nation!==el('nation').value)||!words.every(w=>norm(d.search).includes(w))
  if(!card.hidden)n++
  el('schools').append(card)
 }
 el('count').textContent=my?num(n)+' / '+num(total):n+' of '+total
 el('empty').hidden=n>0
}
const chosen=()=>cards.filter(c=>c.querySelector('.pick').checked)
function sync(){
 const n=chosen().length
 for(const p of document.querySelectorAll('#schools .pick'))p.disabled=!p.checked&&n>=3
 el('compare').textContent=(my?'နှိုင်းယှဉ်ရန်':'Compare')+' ('+num(n)+'/'+num(3)+')'
 el('compare').disabled=n<2
}
el('filters').oninput=filterAB
el('filters').onsubmit=e=>e.preventDefault()
el('schools').onchange=sync
el('clear').onclick=()=>{el('filters').reset();for(const p of document.querySelectorAll('.pick'))p.checked=false;sync();filterAB()}
const dialog=document.querySelector('dialog')
el('compare').onclick=()=>{
 el('comparison').replaceChildren(...chosen().map(c=>{
  const v=c.cloneNode(true);v.hidden=false;v.querySelector('label').remove()
  const x=document.createElement('p');x.className='extra';x.textContent=c.dataset.note
  v.querySelector('.actions').before(x)
  return v
 }))
 dialog.showModal()
}
el('close').onclick=()=>dialog.close()
sync();filterAB()
