const el=id=>document.getElementById(id), form=el('filters'), cap=el('cap'), unit=el('unit')
const norm=t=>t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')
const list=Array.from(document.querySelectorAll('.course'),row=>({row,d:row.dataset,t:norm(row.firstElementChild.textContent)}))
let limit=12
function filter(){
 cap.disabled=!unit.value
 if(cap.disabled)cap.value=''
 const words=norm(el('query').value).trim().split(/\s+/)
 let count=0
 for(const {row,d,t} of list){
 const yes=(!el('aid').checked||d.aid==='1')&&['school','level'].every(k=>!el(k).value||el(k).value===d[k])&&(!el('sub').value||d.sub.split(' ').includes(el('sub').value))&&(!unit.value||(unit.value===d.unit&&+d.fee>0&&(!cap.value||+d.fee<=+cap.value)))&&words.every(w=>t.includes(w))
 row.hidden=!yes||++count>limit
 }
 el('count').textContent=count
 if(document.documentElement.lang==="en")el("count").nextSibling.textContent=count===1?" result":" results"
 el('more').hidden=count<=limit
}
form.oninput=()=>{limit=12;filter()}
el('aid').onchange=form.oninput;
form.onsubmit=e=>e.preventDefault()
el('more').onclick=()=>{limit+=12;filter()}
el('clear').onclick=()=>{el('aid').checked=false;form.reset();form.oninput()}
filter()
