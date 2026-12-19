const out={};
try{ out.drc_check_verbose = await eda.pcb_Drc.check(true,false,true); }catch(e){ out.error=String(e&&e.message||e) }
return out;
