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
