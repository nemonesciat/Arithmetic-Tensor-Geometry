const rank=require('./rank.js');
const input=JSON.parse(require('fs').readFileSync(0,'utf8'));
const search=rank(input.docs.map(x=>x.text));
const results=input.tests.map(({query})=>{
  const ids=search(query).filter(x=>x.score>0).map(x=>input.docs[x.index].paper);
  return [...new Set(ids)];
});
process.stdout.write(JSON.stringify(results));
