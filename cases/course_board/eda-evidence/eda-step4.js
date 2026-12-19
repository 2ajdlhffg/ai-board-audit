const out={nets:{},errors:{}};
async function t(n,f){try{return await f()}catch(e){out.errors[n]=String(e&&e.message||e); return undefined}}
// components
let comps = await t('components', async()=>await eda.pcb_PrimitiveComponent.getAll());
out.componentCount = comps && comps.length;
function call(o,m){ try{ return typeof o[m]==='function'? o[m]() : undefined }catch(e){ return 'ERR:'+e.message } }
if(comps && comps[0]){
  const c=comps[0];
  out.componentSampleKeys=Object.keys(c).slice(0,80);
  out.componentSampleProto=Object.getOwnPropertyNames(Object.getPrototypeOf(c)||{}).slice(0,120);
}
const compInfo=(comps||[]).map(c=>({
  primitiveId: call(c,'getState_PrimitiveId') ?? c.globalIndex ?? c.primitiveId,
  designator: call(c,'getState_Designator') ?? c.designator,
  x: call(c,'getState_X'), y: call(c,'getState_Y'), layer: call(c,'getState_Layer'),
  rawGlobalIndex:c.globalIndex, parentId:c.parentId
}));
out.componentsU6U7U9U10=compInfo.filter(c=>['U6','U7','U9','U10'].includes(c.designator));
out.allComponentIds=compInfo;
for(const net of ['U6_3','U9_3']){
  const p=await eda.pcb_Net.getAllPrimitivesByNet(net);
  out.nets[net]=p.map(o=>({globalIndex:o.globalIndex,num:o.num,net:o.net,layerId:o.layerId,center:o.center,parentId:o.parentId,pcbItemPrimitiveType:o.pcbItemPrimitiveType,type:o.type}));
}
// netlist filtered
const nlStr=await eda.pcb_Net.getNetlist();
try{ const nl=JSON.parse(nlStr); out.netlistFiltered={};
  for(const [uid,c] of Object.entries(nl.components||{})){
    const des=c.props&&c.props.Designator;
    const pins=Object.entries(c.pinInfoMap||{}).filter(([k,v])=>['U6_3','U9_3'].includes(v.net)).map(([k,v])=>({pin:k,...v}));
    if(pins.length) out.netlistFiltered[des||uid]={uid,designator:des,pins};
  }
  out.netlistComponentCount=Object.keys(nl.components||{}).length;
}catch(e){ out.errors.netlistParse=String(e.message||e) }
// highlight test on copy (view state only), then export, then unhighlight
out.highlight={};
out.highlight.U6_3=await t('highlightU6', async()=>await eda.pcb_Net.highlightNet('U6_3'));
out.highlight.U9_3=await t('highlightU9', async()=>await eda.pcb_Net.highlightNet('U9_3'));
// PDF export
let pdf;
pdf=await t('getPdfFile_enum', async()=>await eda.pcb_ManufactureData.getPdfFile('ma-nian-PCB-EDA', (typeof EPCB_PdfOutputMethod!=='undefined'?EPCB_PdfOutputMethod.MULTI_PAGE_PDF:'paged'), {displayAttributesAsMenu:true,showOutlineOnly:false}, {show:false}));
if(!pdf) pdf=await t('getPdfFile_default', async()=>await eda.pcb_ManufactureData.getPdfFile('ma-nian-PCB-EDA'));
out.pdf=pdf?{name:pdf.name,size:pdf.size,type:pdf.type}:null;
if(pdf) out.pdfSave=await t('pdfSave', async()=>await eda.sys_FileSystem.saveFileToFileSystem('E:\\jlc-evidence-20261219\\out\\ma-nian-PCB-EDA.pdf', pdf));
// netlist file
let nlf=await t('getNetlistFile', async()=>await eda.pcb_ManufactureData.getNetlistFile('ma-nian-netlist', (typeof ESYS_NetlistType!=='undefined'?ESYS_NetlistType.JLCEDA_PRO:'JLCEDA')));
out.netlistFile=nlf?{name:nlf.name,size:nlf.size,type:nlf.type}:null;
if(nlf) out.netlistSave=await t('netlistSave', async()=>await eda.sys_FileSystem.saveFileToFileSystem('E:\\jlc-evidence-20261219\\out\\'+(nlf.name||'ma-nian-netlist.txt'), nlf));
out.unhighlight=await t('unhighlightAll', async()=>await eda.pcb_Net.unhighlightAllNets());
return out;
