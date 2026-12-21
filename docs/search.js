// Browsing and all article links work without scripts.
(() => {
  const form = document.querySelector('.tools');
  if (!form) return;
  const input = form.querySelector('input');
  const filters = [...form.querySelectorAll('select')];
  const normalize = s => s.toLowerCase().normalize('NFKD')
    .replace(/[\u0300-\u036f]/g, '').replace(/[^\p{L}\p{N}]+/gu,' ').trim();
  const rows = [...document.querySelectorAll('.row')].map(el => ({
    el, text: normalize([...el.querySelectorAll('.tag,strong,small,.reading-note')].map(x=>x.textContent).join(' ')+' '+el.dataset.search+' '+el.pathname)
  }));
  const list=document.querySelector('#question-list');
  const rank=list ? questionRank(rows.map(r=>r.el.dataset.search)) : null;
  const count = document.querySelector('.count');
  const params = new URLSearchParams(location.search);
  input.value = params.get('q') || '';
  for(const f of filters) f.value = params.get(f.dataset.field) || '';
  const apply = () => {
    const words = normalize(input.value).split(/\s+/);
    let n = 0;
    if (list) {
      for (const {index,score} of rank(input.value)) {
        const el=rows[index].el;
        el.hidden=(input.value.trim()!=='' && !score) ||
          filters.some(f=>f.value && el.dataset[f.dataset.field]!==f.value);
        if (!el.hidden) n++;
        list.appendChild(el);
      }
    } else for (const {el,text} of rows) {
      el.hidden = !(words.every(w=>text.includes(w)) && filters.every(f=>!f.value || el.dataset[f.dataset.field]===f.value));
      if (!el.hidden) n++;
    }
    count.textContent = n ? n+' of '+rows.length+' entries' : 'No matches. Clear the filters or try fewer words.';
    const q = new URLSearchParams();
    if (input.value) q.set('q',input.value);
    filters.forEach(f=>{if(f.value) q.set(f.dataset.field, f.value)});
    if (location.protocol !== 'file:') history.replaceState(null,'',location.pathname+(q.size?'?'+q:'')+location.hash);
  };
  form.hidden = false;
  form.addEventListener('input',apply);
  form.addEventListener('submit',e=>{e.preventDefault();apply()});
  form.addEventListener('reset',e=>{
    e.preventDefault(); input.value='';filters.forEach(f=>f.selectedIndex=0);apply();input.focus();
  });
  apply();
})();
