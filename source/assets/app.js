const buttons=document.querySelectorAll('#countries .filters button')
buttons.forEach(b=>b.onclick=()=>{
 buttons.forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',String(x===b))})
 document.querySelectorAll('#countries .card').forEach(c=>c.hidden=!!b.dataset.region&&c.dataset.region!==b.dataset.region)
})
