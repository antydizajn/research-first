import { list } from '@vercel/blob';
function kappa(pairs){
  const cats=['correct','borderline','wrong'];
  const n=pairs.length; if(!n) return null;
  const po=pairs.filter(([a,b])=>a===b).length/n;
  let pe=0;
  for(const c of cats){
    pe+=(pairs.filter(([a])=>a===c).length/n)*(pairs.filter(([,b])=>b===c).length/n);
  }
  return pe===1?null:{n,observed_agreement:+po.toFixed(4),cohen_kappa:+((po-pe)/(1-pe)).toFixed(4)};
}
export default async function handler(req,res){
  const key=req.headers['x-export-key'];
  if(!process.env.EXPORT_KEY||key!==process.env.EXPORT_KEY)
    return res.status(401).json({error:'export key required in header x-export-key'});
  const map=JSON.parse(process.env.ARM_MAP_JSON||'{}');
  if(!Object.keys(map).length) return res.status(500).json({error:'arm map missing'});
  let blobs=[],cursor;
  do{
    const page=await list({prefix:'v2/ratings/',cursor,limit:1000});
    blobs=blobs.concat(page.blobs); cursor=page.cursor;
    if(!page.hasMore) break;
  }while(cursor);
  const rows=[];let excluded=0;
  const fetched=[];
  for(let i=0;i<blobs.length;i+=50){
    fetched.push(...await Promise.all(blobs.slice(i,i+50).map(async bl=>{
      const r=await fetch(bl.url,{headers:{Authorization:`Bearer ${process.env.BLOB_READ_WRITE_TOKEN}`}});
      return r.ok?await r.json():null;})));
  }
  for(const rec of fetched){
    if(!rec){excluded++;continue;}
    const m=map[rec.blind_id];
    if(!m||String(rec.rater).toLowerCase().startsWith('test-')){excluded++;continue;}
    rows.push({...rec,task_id:m.task_id,arm:m.arm,layer:m.layer});
  }
  rows.sort((a,b)=>a.blind_id.localeCompare(b.blind_id)||a.rater.localeCompare(b.rater));
  const byBlind={};
  for(const r of rows){(byBlind[r.blind_id]=byBlind[r.blind_id]||[]).push(r);}
  const raters=[...new Set(rows.map(r=>r.rater))];
  const pairKappa={};
  for(let i=0;i<raters.length;i++)for(let j=i+1;j<raters.length;j++){
    const pairs=Object.values(byBlind)
      .map(rs=>[rs.find(r=>r.rater===raters[i]),rs.find(r=>r.rater===raters[j])])
      .filter(([a,b])=>a&&b).map(([a,b])=>[a.answer_label,b.answer_label]);
    pairKappa[`${raters[i]} vs ${raters[j]}`]=kappa(pairs);
  }
  const coverage={records_total:64,records_with_2plus_raters:Object.values(byBlind).filter(rs=>new Set(rs.map(r=>r.rater)).size>=2).length,
    ratings_total:rows.length,excluded_test_or_invalid:excluded,raters};
  if(req.query.format==='csv'){
    const cols=['blind_id','task_id','arm','layer','rater','answer_label','gold_true','comment','seconds','submitted_at'];
    const esc=v=>{let s=String(v??'');if(/^\s*[=+\-@\t\r|]/.test(s))s="'"+s;return `"${s.replaceAll('"','""')}"`};
    res.setHeader('Content-Type','text/csv; charset=utf-8');
    res.setHeader('Content-Disposition','attachment; filename="human-eval-export.csv"');
    return res.status(200).send([cols.join(','),...rows.map(r=>cols.map(c=>esc(r[c])).join(','))].join('\n'));
  }
  return res.status(200).json({coverage,pairwise_cohen_kappa:pairKappa,rows});
}
