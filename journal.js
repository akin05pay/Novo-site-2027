const search=document.querySelector('.filters input')
if(search){
 const category=document.querySelector('.filters select')
 const fold=value=>value.toLowerCase().normalize('NFD').replace(/\p{M}/gu,'').trim()
 const cards=[...document.querySelectorAll('.story')]
 function filter(){
  for(const item of cards) item.hidden=!!((category.value && item.dataset.kind!==category.value)||!fold(item.textContent).includes(fold(search.value)))
  document.querySelector('#empty').hidden=cards.some(item=>!item.hidden)
 }
 search.oninput=category.onchange=filter
 filter()
}

const pt=document.documentElement.lang.startsWith('pt')
const tr=(en,br)=>pt?br:en
const canonical=new URL(document.querySelector('link[rel=canonical]').href)
const shareTitle=document.querySelector('h1').textContent
const copyButton=document.querySelector('#copy')
if(copyButton){
 const native=document.querySelector('#native')
 const status=document.querySelector('.social span')
 const copy=async()=>{
  try{await navigator.clipboard.writeText(canonical.href);status.textContent=tr('Link copied','Link copiado')}
  catch{window.prompt(tr('Copy this address','Copie este endereço'),canonical.href)}
 }
 copyButton.hidden=false
 copyButton.onclick=copy
 if(navigator.share){
  native.hidden=false
  native.onclick=async()=>{try{await navigator.share({title:shareTitle,url:canonical.href})}catch(err){if(err.name!=='AbortError')await copy()}}
 }
}
const endpoint='https://vdlmabavnssdphgqodvk.supabase.co/rest/v1/akin_insights_inbox'
const publicKey='sb_publishable_oviwTQ9ZX4PBRmXxSSI2Qw_AAGqjavI'
const discussion=document.querySelector('#discussion')
if(discussion){
 discussion.ontoggle=async()=>{
  if(!discussion.open)return
  const list=document.querySelector('#responses')
  list.textContent=tr('Loading…','Carregando…')
  try{
   const params=new URLSearchParams({select:'author,body,created_at',page:'eq.'+canonical.pathname,order:'created_at.desc',limit:'50'})
   const res=await fetch(endpoint+'?'+params,{headers:{apikey:publicKey},cache:'no-store',signal:AbortSignal.timeout(12000)})
   if(!res.ok)throw Error()
   const entries=await res.json()
   list.replaceChildren()
   if(!entries.length)list.textContent=tr('No approved comments yet.','Ainda não há comentários aprovados.')
   for(const entry of entries){
    const name=document.createElement('strong'), body=document.createElement('p')
    name.textContent=entry.author+' · '+new Date(entry.created_at).toLocaleDateString(pt?'pt-BR':'en-GB',{timeZone:'America/Sao_Paulo'})
    body.textContent=entry.body
    list.append(name,body)
   }
  }catch{list.textContent=tr('Comments unavailable. Reopen to retry.','Comentários indisponíveis. Reabra para tentar novamente.')}
 }
}
function reveal(){
 if(['#discussion','#contribute'].includes(location.hash)){
  const el=document.querySelector(location.hash)
  if(el){el.open=true;el.scrollIntoView()}
 }
}
window.addEventListener('hashchange',reveal)
document.querySelector('.social a[href="#discussion"]')?.addEventListener('click',()=>discussion.open=true)
reveal()
for(const form of document.querySelectorAll('.inbox')){
 const button=form.querySelector('button')
 const status=form.querySelector('[role=status]')
 button.disabled=false
 form.onsubmit=async e=>{
  e.preventDefault()
  if(button.disabled)return
  const data=Object.fromEntries([...new FormData(form)].map(([k,v])=>[k,v.trim()]))
  if(data.website)return
  delete data.website
  if(data.author.length<2||data.body.length<8||(data.title!==undefined&&data.title.length<5)){
   status.textContent=tr('Check the length of the fields.','Confira o tamanho dos campos.');return
  }
  data.kind=form.dataset.kind
  data.page=canonical.pathname
  data.consent=true
  button.disabled=true
  status.textContent=tr('Sending…','Enviando…')
  try{
   const res=await fetch(endpoint,{method:'POST',headers:{apikey:publicKey,'Content-Type':'application/json',Prefer:'return=minimal'},body:JSON.stringify(data),signal:AbortSignal.timeout(20000)})
   if(res.status===429){status.textContent=tr('Please wait a minute and retry.','Aguarde um minuto e tente novamente.');return}
   if(!res.ok)throw Error()
   form.reset()
   status.textContent=data.kind==='comment'?tr('Received for moderation.','Comentário recebido para moderação.'):tr('Received privately by the editorial team.','Texto recebido em privado pela redação.')
  }catch{status.textContent=tr('Submission not confirmed. Copy your text before retrying.','Envio não confirmado. Copie seu texto antes de tentar novamente.')}
  finally{button.disabled=false}
 }
}
