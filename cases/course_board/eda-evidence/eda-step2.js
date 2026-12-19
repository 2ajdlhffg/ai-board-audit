const out={steps:{},errors:{}};
async function t(n,f){try{out.steps[n]=await f()}catch(e){out.errors[n]={message:String(e&&e.message||e),code:e&&e.code,name:e&&e.name}}}
await t('drc_getDrcResult_before', async()=>await eda.pcb_Drc.getDrcResult());
await t('drc_checkDetailed', async()=>await eda.pcb_Drc.checkDetailed({includeGroups:true}));
await t('drc_check_bool', async()=>await eda.pcb_Drc.check(true,false,false));
await t('drc_getDrcResult_after', async()=>await eda.pcb_Drc.getDrcResult());
return out;
