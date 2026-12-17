document.querySelectorAll('.chapter').forEach(section=>{
 section.querySelectorAll('input').forEach((box,i)=>{
  const key='abtrow-prep-v1-'+section.id+'-'+i;
  try{box.checked=localStorage.getItem(key)==='1'}catch{}
  box.addEventListener('change',()=>{try{localStorage.setItem(key,box.checked?'1':'0')}catch{}})
 })
})
function syncLanguage(){const link=document.querySelector('a.lang');if(link)link.hash=location.hash}
syncLanguage()
window.addEventListener('hashchange',syncLanguage)
