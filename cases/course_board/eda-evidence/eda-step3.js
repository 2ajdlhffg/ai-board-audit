const out={};
function describe(o){
  if(o==null) return o;
  if(Array.isArray(o)) return o.map(describe);
  if(typeof o!=='object') return o;
  const d={_keys:Object.keys(o).slice(0,60)};
  // try common getters
  const proto=Object.getPrototypeOf(o);
  d._protoMethods=proto?Object.getOwnPropertyNames(proto).slice(0,120):[];
  for(const k of Object.keys(o).slice(0,40)){ const v=o[k]; if(v==null||['string','number','boolean'].includes(typeof v)) d[k]=v; }
  return d;
}
for(const net of ['U6_3','U9_3']){
  try{ const p=await eda.pcb_Net.getAllPrimitivesByNet(net); out[net]={type:typeof p,isArray:Array.isArray(p),len:p&&p.length,keys:p&&!Array.isArray(p)?Object.keys(p):undefined,sample:describe(Array.isArray(p)?p.slice(0,4):p)}; }
  catch(e){ out[net]={error:String(e&&e.message||e)} }
}
try{ out.netlist_type = typeof (await eda.pcb_Net.getNetlist()); const nl=await eda.pcb_Net.getNetlist(); out.netlist_sample = typeof nl==='string'? nl.slice(0,2000) : describe(nl); }catch(e){ out.netlist_error=String(e&&e.message||e) }
return out;
