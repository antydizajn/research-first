import { put, list } from '@vercel/blob';
import { createHash } from 'node:crypto';
const LABELS=['correct','borderline','wrong'];
const sha=s=>createHash('sha256').update(s).digest('hex');
async function bound(rater,token){
  const reg=await list({prefix:`v2/raters/${rater}.json`,limit:1});
  if(!reg.blobs.length) return false;
  const r=await fetch(reg.blobs[0].url,{headers:{Authorization:`Bearer ${process.env.BLOB_READ_WRITE_TOKEN}`}});
  const saved=await r.json();
  return saved.token_sha256===sha(token);
}
export default async function handler(req,res){
  if(req.method!=='POST') return res.status(405).json({error:'POST only'});
  const b=typeof req.body==='string'?JSON.parse(req.body||'{}'):(req.body||{});
  const rater=String(b.rater||'').trim().toLowerCase(), blind=String(b.blind_id||'');
  const token=String(req.headers['x-rater-token']||'');
  if(!/^[A-Za-z0-9_-]{2,40}$/.test(rater)||token.length<16) return res.status(400).json({error:'rater code and token required'});
  if(!/^V2R(00[1-9]|0[1-5][0-9]|06[0-4])$/.test(blind)) return res.status(400).json({error:'bad blind_id'});
  if(!LABELS.includes(b.answer_label)) return res.status(400).json({error:'bad answer_label'});
  const goldMap=JSON.parse(process.env.GOLD_JSON||'{}');
  if(!goldMap[blind]) return res.status(500).json({error:'gold map missing'});
  if(!(await bound(rater,token))){
    // bind on first contact, same rule as submit
    try{ await put(`v2/raters/${rater}.json`,JSON.stringify({rater,token_sha256:sha(token),bound_at:new Date().toISOString()}),
      {access:'private',addRandomSuffix:false,allowOverwrite:false,contentType:'application/json'});
    }catch(e){ if(!(await bound(rater,token))) return res.status(403).json({error:'rater code bound to another browser token'}); }
  }
  const stage=await list({prefix:`v2/stage/${rater}/${blind}.json`,limit:1});
  if(stage.blobs.length){
    const r=await fetch(stage.blobs[0].url,{headers:{Authorization:`Bearer ${process.env.BLOB_READ_WRITE_TOKEN}`}});
    const saved=await r.json();
    if(saved.answer_label!==b.answer_label)
      return res.status(409).json({error:'answer judgement locked',locked_answer_label:saved.answer_label});
  }else{
    await put(`v2/stage/${rater}/${blind}.json`,
      JSON.stringify({rater,blind_id:blind,answer_label:b.answer_label,locked_at:new Date().toISOString()}),
      {access:'private',addRandomSuffix:false,allowOverwrite:false,contentType:'application/json'});
  }
  return res.status(200).json({blind_id:blind,...goldMap[blind]});
}
