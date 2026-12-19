const out = {steps:{}, errors:{}};
async function tryStep(name, fn){ try{ out.steps[name]=await fn(); }catch(e){ out.errors[name]=String(e && e.message || e); } }
await tryStep('waitForReady', async()=> await eda.dmt_Project.waitForReady());
let pcbs=[];
for(let i=0;i<20;i++){ pcbs = await eda.dmt_Pcb.getAllPcbsInfo(); if(pcbs && pcbs.length) break; await new Promise(r=>setTimeout(r,750)); }
out.pcbs = pcbs;
if(!pcbs.length) throw new Error('no pcbs');
const tabId = await eda.dmt_EditorControl.openDocument(pcbs[0].uuid);
out.tabId = tabId;
out.ready = tabId ? await eda.dmt_EditorControl.waitForDocumentReady(tabId, 60000) : false;
await new Promise(r=>setTimeout(r,2000));
await tryStep('ratlineStatus', async()=> await eda.pcb_Document.getCalculatingRatlineStatus());
await tryStep('ratlines_all', async()=> await eda.pcb_Document.getRatlines({limit:500}));
await tryStep('ratlines_U6_3', async()=> await eda.pcb_Document.getRatlines({net:'U6_3',limit:200}));
await tryStep('ratlines_U9_3', async()=> await eda.pcb_Document.getRatlines({net:'U9_3',limit:200}));
await tryStep('allNetsName', async()=> await eda.pcb_Net.getAllNetsName());
await tryStep('net_U6_3', async()=> await eda.pcb_Net.getNet('U6_3'));
await tryStep('net_U9_3', async()=> await eda.pcb_Net.getNet('U9_3'));
await tryStep('netLength_U6_3', async()=> await eda.pcb_Net.getNetLength('U6_3'));
await tryStep('netLength_U9_3', async()=> await eda.pcb_Net.getNetLength('U9_3'));
return out;
