const buttons=document.querySelectorAll('button:not(#budget button)')
buttons.forEach((b,i)=>b.onclick=()=>{
 buttons.forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',String(x===b))})
 document.querySelectorAll('.card').forEach((c,j)=>c.hidden=!!i&&i!==(j<3?1:2))
})
