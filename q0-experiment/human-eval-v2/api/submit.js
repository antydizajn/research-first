import { put, list } from '@vercel/blob';
import { createHash } from 'node:crypto';
const LABELS=['correct','borderline','wrong'];
const GOLD=['yes','no','unknown'];
const sha=s=>createHash('sha256').update(s).digest('hex');
export default async function handler(req,res){
  if(req.method!=='POST') return res.status(405).json({error:'POST only'});
  const b=typeof req.body==='string'?JSON.parse(req.body||'{}'):(req.body||{});
  const rater=String(b.rater||'').trim().toLowerCase().slice(0,40);
  const blind=String(b.blind_id||'');
  const token=String(req.headers['x-rater-token']||'');
  if(!/^[A-Za-z0-9_-]{2,40}$/.test(rater)) return res.status(400).json({error:'rater code: 2-40 letters/digits/-/_'});
  if(token.length<16) return res.status(400).json({error:'rater token required'});
  if(!/^V2R(00[1-9]|0[1-5][0-9]|06[0-4])$/.test(blind)) return res.status(400).json({error:'bad blind_id'});
  if(!LABELS.includes(b.answer_label)) return res.status(400).json({error:'bad answer_label'});
  if(!GOLD.includes(b.gold_true)) return res.status(400).json({error:'bad gold_true'});
  // First submit for a code binds it to this browser token; later submits must match.
  const reg=await list({prefix:`v2/raters/${rater}.json`,limit:1});
  if(reg.blobs.length){
    const r=await fetch(reg.blobs[0].url,{headers:{Authorization:`Bearer ${process.env.BLOB_READ_WRITE_TOKEN}`}});
    const saved=await r.json();
    if(saved.token_sha256!==sha(token)) return res.status(403).json({error:'rater code already bound to another browser token'});
  }else{
    try{ await put(`v2/raters/${rater}.json`,JSON.stringify({rater,token_sha256:sha(token),bound_at:new Date().toISOString()}),
      {access:'private',addRandomSuffix:false,allowOverwrite:false,contentType:'application/json'});
    }catch(e){ return res.status(403).json({error:'rater code bound to another browser token'}); }
  }
  const stage=await list({prefix:`v2/stage/${rater}/${blind}.json`,limit:1});
  if(!stage.blobs.length) return res.status(409).json({error:'reveal gold first: answer judgement not locked'});
  const sr=await fetch(stage.blobs[0].url,{headers:{Authorization:`Bearer ${process.env.BLOB_READ_WRITE_TOKEN}`}});
  const locked=await sr.json();
  if(locked.answer_label!==b.answer_label)
    return res.status(409).json({error:'answer judgement locked',locked_answer_label:locked.answer_label});
  const seconds=Math.min(86400,Math.max(0,Number(b.seconds)||0));
  const rec={rater,blind_id:blind,answer_label:b.answer_label,gold_true:b.gold_true,
    comment:String(b.comment||'').slice(0,500),seconds,
    submitted_at:new Date().toISOString()};
  try{ await put(`v2/ratings/${rater}/${blind}.json`,JSON.stringify(rec),
    {access:'private',addRandomSuffix:false,allowOverwrite:false,contentType:'application/json'});
  }catch(e){ return res.status(409).json({error:'record already rated by this code, ratings are append-only'}); }
  return res.status(200).json({ok:true,blind_id:blind});
}
