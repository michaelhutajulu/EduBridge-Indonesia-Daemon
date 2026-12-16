const pages=[['home','Ringkasan',''],['explore','Eksplorasi',''],['pin','Profil',' Provinsi'],['target','Prioritas','']];
function navigate(page){
 if(page===1&&S.subset.length&&!S.subset.includes(S.p))S.p=S.subset[0];
 S.page=page;render(true)
}
function render(top=false){
 const y=window.scrollY;
 if(S.p===S.compare) S.compare='';
 $('#tooltip').hidden=true;
 for(const chart of $$('.plot'))Plotly.purge(chart);
 $('#header').innerHTML=`<div class="wrap"><button class="brand" data-page="0">${logo}<div>EduBridge<span>Indonesia</span></div></button>
 <nav class="nav" aria-label="Navigasi utama">${pages.map(([icon,n,ext],i)=>`<button class="${S.page===i?'active':''}" data-page="${i}" ${S.page===i?'aria-current="page"':''}>${ic(icon)}<span>${n}<span class="long">${ext}</span></span></button>`).join('')}</nav>${btn('method','Metode & data','book')}</div>`;
 $('#main').innerHTML=[overview,explore,detail,priority][S.page]();
 $('#foot').innerHTML=`<div class="row"><span>EduBridge Indonesia · Daemon · Institut Teknologi Del</span>${btn('method','Sumber dan metode','book','link')}</div>`;
 if(S.page===0)mountMap();
 if(S.page===1&&S.subset.length){scatter('#scaleChart',A,U,true);scatter('#povertyChart',P,A,false)}
 if(S.page===3)tally();
 window.scrollTo(0,top?0:y)
}
document.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b)return;
 const {page,act,pick,target,group,val,sort}=b.dataset;
 if(page!=null)return navigate(+page);
 if(pick){S.p=pick;if(+target===3){render();$('#result').scrollIntoView({block:'start'})}else navigate(+target);return}
 if(sort){S.dir=S.sortKey===sort?-S.dir:1;S.sortKey=sort;$('#regionTable').innerHTML=regionTable();return}
 if(group){
  if(group==='preset')S.w=[...presets[+val]];
  else if(group==='order')S.order=+val;
  else if(group==='t'){S.t=val;S.sortKey=A;S.dir=1}
  else if(group==='limit')S.limit=val;
  render();return
 }
 switch(act){
 case 'close':$('#modal').close();break;
 case 'method':methodology();break;
 case 'more':S.expanded=!S.expanded;render();break;
 case 'zoom0':case 'zoom1':case 'zoom2':
  S.zoom=act==='zoom2'?1:Math.max(1,Math.min(8,S.zoom*(act==='zoom0'?2:.5)));
  adjustZoom();$('.land').style.touchAction=S.zoom>1?'none':'pan-y';break;
 case 'data':exportRows(ALL,'38_provinsi');break;
 case 'exportProfile':exportRows([S.p,S.compare].filter(Boolean),'profil');break;
 case 'exportFilter':exportRows(selection(),'wilayah');break;
 case 'exportRank':exportRank();break;
 case 'regions':chooseRegions();break;
 case 'reset':S.subset=[...ALL];S.t='SMA';S.sortKey=A;S.dir=1;S.p=sorted(A)[0];render();break;
 case 'base':S.w=[...presets[0]];render();break;
 case 'clearRank':S.limit='all';S.rFilter='';render();break;
 }
});
document.addEventListener('change',e=>{
 const v=e.target.value;
 switch(e.target.id){
 case 'province':S.p=v;if(S.compare===S.p)S.compare='';break;
 case 'compare':S.compare=v;break;
 case 'metric':S.metric=v;S.order=v.startsWith('dropout_')||v===P?-1:1;break;
 case 'rFilter':S.rFilter=v;break;
 default:return
 }
 render()
});
document.addEventListener('input',e=>{
 const i=e.target.dataset.weight;if(i==null)return;
 const v=e.target.value===''?null:+e.target.value;
 S.w[i]=v;
 if(e.target.type==='number')$('#slide'+i).value=v??0;else $('#num'+i).value=v;
 $$('[data-group=preset]').forEach(b=>{
 const on=presets[+b.dataset.val].every((w,i)=>w===S.w[i]);b.classList.toggle('on',on);b.setAttribute('aria-pressed',String(on))});
 tally()
});
render(true);
