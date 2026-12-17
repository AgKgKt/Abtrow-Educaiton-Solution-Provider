const el=id=>document.getElementById(id), form=el('filters'), cap=el('cap'), unit=el('unit')
const norm=t=>t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')
const list=Array.from(document.querySelectorAll('.course'),row=>({row,d:row.dataset,t:norm(row.firstElementChild.textContent)}))
let limit=12
function filter(){
 cap.disabled=!unit.value
 if(cap.disabled)cap.value=''
 const words=norm(el('query').value).trim().split(/\s+/)
 let count=0;const matched=new Set()
 for(const {row,d,t} of list){
 const yes=(!el('aid').checked||d.aid==='1')&&['school','level'].every(k=>!el(k).value||el(k).value===d[k])&&(!el('sub').value||d.sub.split(' ').includes(el('sub').value))&&(!unit.value||(unit.value===d.unit&&+d.fee>0&&(!cap.value||+d.fee<=+cap.value)))&&words.every(w=>t.includes(w))
 if(yes)matched.add(d.school)
 row.hidden=!yes||++count>limit
 }
 for(const c of cards)c.hidden=!matched.has(c.dataset.key)
 el("found").textContent=matched.size+(my?" ကျောင်း":matched.size===1?" institution":" institutions")
 el("empty").hidden=count>0
 el('count').textContent=count
 if(document.documentElement.lang==="en")el("count").nextSibling.textContent=count===1?" result":" results"
 el('more').hidden=count<=limit
}
form.oninput=()=>{limit=12;filter()}
el('aid').onchange=form.oninput;
form.onsubmit=e=>e.preventDefault()
el('more').onclick=()=>{limit+=12;filter()}
el('clear').onclick=()=>{el('aid').checked=false;form.reset();for(const p of picks)p.checked=false;sync();form.oninput()}
const my=document.documentElement.lang==='my',cards=[...el('schools').children],picks=cards.map(c=>c.querySelector('.pick'))
function sync(){
 const n=picks.filter(p=>p.checked).length
 for(const p of picks)p.disabled=!p.checked&&n>=3
 el('compare').disabled=n<2
 el('compare').textContent=(my?'နှိုင်းယှဉ်ရန်':'Compare')+' ('+n+'/3)'
}
el('schools').onchange=sync
const dialog=document.querySelector('dialog')
el('compare').onclick=()=>{
 el('comparison').replaceChildren(...cards.filter((c,i)=>picks[i].checked).map(c=>{
  let v=c.cloneNode(true);v.hidden=false;v.querySelector('label').remove();return v
 }))
 dialog.showModal()
}
el('close').onclick=()=>dialog.close()
sync();filter()
