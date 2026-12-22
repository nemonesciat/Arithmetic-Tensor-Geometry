'use strict';
const byId = id => document.getElementById(id);
const params = new URLSearchParams(location.search);
const entries = JSON.parse(byId('entries').textContent);
const fields = ['q','kind','paper'].map(byId);
for (const el of fields) el.value = params.get(el.id) || '';
const search = entries.map(row => row.slice(1).join(' ').toLowerCase());
function tag(name, text, cls='') {
  const el = document.createElement(name);
  el.className = cls;
  el.textContent = text;
  return el;
}
let limit = 50;
function render() {
  const [q,kind,paper] = fields.map(el => el.value.trim());
  const tokens = q.toLowerCase().split(/\s+/);
  const active = Boolean(q || kind || paper);
  byId('papers').hidden = active;
  byId('matches').hidden = !active;
  if (!active) return;
  const hits = entries.filter((r,i) => (!kind || kind === r[4]) &&
    (!paper || r[5].split(' ').includes(paper)) && tokens.every(t => search[i].includes(t)));
  byId('count').textContent = hits.length + ' matches · showing ' + Math.min(limit,hits.length);
  byId('more').hidden = hits.length <= limit;
  byId('list').replaceChildren(...hits.slice(0,limit).map(([url,id,title,desc,type]) => {
    const link = tag('a','','row');
    link.href = url;
    const heading = tag('strong',title);
    heading.append(tag('small',desc));
    link.append(tag('span',type+' · '+id,'tag'),heading,tag('span','↗'));
    return link;
  }));
}
function change() {
  const next = new URLSearchParams();
  for (const el of fields) if (el.value) next.set(el.id,el.value);
  history.replaceState(null,'',location.pathname+(next.size?'?'+next:''));
  limit = 50;
  render();
}
for (const el of fields) el.addEventListener('input',change);
byId('clear').onclick = () => {fields.forEach(el => el.value = ''); change();};
byId('more').onclick = () => {limit += 50; render();};
byId('filters').hidden = false;
render();
