const METRICS={
 [A]:['APS usia 16–18','BPS 2026',[60,70,N[A],85],2,'%'],
 dropout_sma_pct:['Putus sekolah SMA','Kemendikdasmen 2025/2026',[.05,.1,.2,.5],3,'%'],
 dropout_smk_pct:['Putus sekolah SMK','Kemendikdasmen 2025/2026',[.1,.25,.5,1],3,'%'],
 [P]:['Kemiskinan','BPS Maret 2026',[5,N[P],12,20],2,'%'],
 sma_students_per_teacher:['Siswa per guru SMA','Statistik SMA 2025/2026',[12,14,16,18],2,''],
 smk_students_per_teacher:['Siswa per guru SMK','Statistik SMK 2025/2026',[12,14,16,18],2,'']
};

function metricVal(p){const m=METRICS[S.metric];return f(D[p][S.metric],m[3])+m[4]}
function ranges(){
 const b=METRICS[S.metric][2],colors=['#de8346','#f1c476','#9bd6cc','#38a599','#00665f'];
 if([P,'dropout_sma_pct','dropout_smk_pct'].includes(S.metric))colors.reverse();
 return [colors,b]
}
function geoPath(geometry){
 const polygons=geometry.type==='Polygon'?[geometry.coordinates]:geometry.coordinates;
 return polygons.map(p=>p.map(r=>r.map(([x,y],i)=>(i?'L':'M')+((x-94)*20).toFixed(2)+' '+((6.7-y)*20).toFixed(2)).join('')+'Z').join('')).join('')
}
const paths=Object.fromEntries(DATA.geo.map(d=>[d.id,geoPath(d.geometry)]));
const center={x:480,y:182};
function mapSVG(){
 const [colors,b]=ranges();
 const path=p=>`<path data-geo="${p}" aria-label="${nameOf(p)}, ${metricVal(p)}" role="button" tabindex="0" class="${S.p===p?'chosen':''}" d="${paths[p]}" fill-rule="evenodd" fill="${colors[b.filter(n=>D[p][S.metric]>=n).length]}"/>`;
 return `<svg class="land" viewBox="0 0 960 365" aria-label="Peta interaktif provinsi Indonesia" role="group">${ALL.filter(p=>p!==S.p).map(path).join('')}${path(S.p)}</svg>`
}
function adjustZoom(){
 const el=$('.land');if(!el)return;
 const w=960/S.zoom,h=365/S.zoom;
 center.x=Math.min(960-w/2,Math.max(w/2,center.x));center.y=Math.min(365-h/2,Math.max(h/2,center.y));
 el.setAttribute('viewBox',[center.x-w/2,center.y-h/2,w,h].join(' '));
}
function mountMap(){
 adjustZoom();const el=$('.land');let drag=null,moved=false;
 el.style.touchAction=S.zoom>1?'none':'pan-y';
 el.onpointerdown=e=>{moved=false;if(S.zoom>1)drag=[e.clientX,e.clientY,center.x,center.y]};
 el.onpointermove=e=>{
 if(drag&&e.buttons){const dx=e.clientX-drag[0],dy=e.clientY-drag[1];
 if(Math.abs(dx)+Math.abs(dy)>4){moved=true;el.setPointerCapture(e.pointerId);$('#tooltip').hidden=true;
 const k=960/(el.getBoundingClientRect().width*S.zoom);center.x=drag[2]-dx*k;center.y=drag[3]-dy*k;adjustZoom();return}}
 const p=e.target.dataset.geo,tt=$('#tooltip');if(!p||e.pointerType==='touch'){tt.hidden=true;return}
 tt.innerHTML=`<b>${nameOf(p)}</b><br>${METRICS[S.metric][0]} · ${metricVal(p)}<br>${METRICS[S.metric][1]}`;
 tt.hidden=false;tt.style.left=Math.max(5,Math.min(e.clientX+14,innerWidth-tt.offsetWidth-8))+'px';tt.style.top=Math.max(5,e.clientY-tt.offsetHeight-8)+'px'
 };
 el.onpointerup=el.onpointercancel=()=>drag=null;el.onpointerleave=()=>$('#tooltip').hidden=true;
 el.onclick=e=>{const p=e.target.dataset.geo;if(p&&!moved){S.p=p;render(false);if(innerWidth<930)$('#spot').scrollIntoView({block:'center'})}};
 el.onkeydown=e=>{if(['Enter',' '].includes(e.key)){e.preventDefault();S.p=e.target.dataset.geo;render(false);$('#province').focus({preventScroll:true})}};
 const group=$('.watermark g');if(group){const b=group.getBBox();group.parentNode.setAttribute('viewBox',[b.x-3,b.y-3,b.width+6,b.height+6].join(' '))}
}
function overview(){
 const m=METRICS[S.metric], [colors,b]=ranges(),d=D[S.p],key=S.metric;
 const label=x=>x.toLocaleString('id-ID',{maximumFractionDigits:3});
 const legend=colors.map((c,i)=>`<span><i class="swatch" style="background:${c}"></i>${i===0?'&lt; '+label(b[0]):i===4?'≥ '+label(b[3]):label(b[i-1])+' – &lt;'+label(b[i])}${m[4]}</span>`).join('');
 const rank=sorted(key);if(S.order===-1)rank.reverse();
 const ref=key in N?N[key]:key.endsWith('teacher')?DATA.ref[key.slice(0,3).toUpperCase()].students_per_teacher:M[key];
 const cmp=key in N?'nasional':key.endsWith('teacher')?'rasio 38 provinsi':'median provinsi';
 const diff=d[key]-ref, p=sorted(A),q=p.at(-1),lo=p[0],n=ALL.filter(x=>D[x][A]<N[A]).length;
 const detail=[A,'dropout_sma_pct','dropout_smk_pct',P].filter(k=>k!==key).slice(0,3);
 const max=key===A?100:Math.max(...ALL.map(k=>D[k][key]));
 return heading('Akses pendidikan menengah','Di mana partisipasi sekolah usia 16–18 tahun paling rendah, dan wilayah mana yang perlu dikaji lebih dulu?',btn('data','Unduh data','download'))+
 `<div class="stack"><div class="kpis">
 ${kpi('APS usia 16–18',pct(N[A]),'Indonesia · BPS 2026','cap')}
 ${kpi('Tidak sedang sekolah',pct(100-N[A]),'Usia 16–18 · BPS 2026','users')}
 ${kpi('Selisih partisipasi',f(N.aps_13_15_pct-N[A])+' pp','Usia 13–15 dan 16–18 · 2026','gap')}
 ${kpi('Di bawah APS nasional',n+' <span class="muted" style="font-size:20px">/ '+ALL.length+'</span>','Provinsi · Usia 16–18 · 2026','map')}
 </div>
 <div class="cols"><section class="card">
 ${head('Peta pendidikan Indonesia',m[1]+' · Pilih provinsi pada peta',select('metric',Object.entries(METRICS).map(([k,v])=>[k,v[0]]),key,'Indikator peta'))}
 <div class="mapbox">${mapSVG()}<div class="zoom">${['plus','minus','reset'].map((v,i)=>`<button class="square" data-act="zoom${i}" aria-label="${['Perbesar','Perkecil','Atur ulang peta'][i]}">${ic(v)}</button>`).join('')}</div><div class="scale flex">${legend}</div></div>
 <div class="note">${credit}</div></section>
 <aside class="card spot" id="spot"><svg class="watermark" aria-hidden="true"><g><path d="${paths[S.p]}" fill="#6ed8bd"/></g></svg>
 <div class="eyebrow flex">${ic('pin')} Sorotan provinsi</div>${pv()}
 <div><small>${m[0]} · ${m[1]}</small><div class="focus"><b>${metricVal(S.p)}</b></div><span class="delta ${diff>=0?'up':''}">${f(Math.abs(diff),m[3])} ${m[4]?'pp':'siswa/guru'} ${diff<0?'di bawah':diff>0?'di atas':'dari'} ${cmp}</span></div>
 <div class="metrics">${detail.map(k=>`<div class="row fact"><span>${METRICS[k][0]}</span><b>${pct(d[k],METRICS[k][3])}</b></div>`).join('')}<small>BPS 2026 · Kemendikdasmen 2025/2026</small></div>
 ${go(2,'Lihat profil provinsi','btn')}</aside></div>
 <div class="duo"><section class="card">${head('Partisipasi menurut usia','APS Indonesia · BPS 2026')}
 ${ageChart()}<p class="callout pad">Selisih ${f(N.aps_13_15_pct-N[A])} poin persentase membandingkan dua kelompok umur. Selisih tersebut tidak mengukur persentase siswa yang putus sekolah.</p></section>
 <section class="card">${head('Peringkat provinsi',m[0]+' · '+m[1],choices('order',[[1,'Terendah'],[-1,'Tertinggi']],S.order))}
 <div class="rankList ${S.expanded?'full':''}">${rank.slice(0,S.expanded?38:5).map(p=>`<button data-pick="${p}" data-target="0" class="rank"><span>${nameOf(p)}</span><div class="track"><i style="width:${D[p][key]/max*100}%;background:${p===S.p?'#cd782f':'#269c90'}"></i></div><b>${metricVal(p)}</b></button>`).join('')}</div>
 <div class="pad">${btn('more',S.expanded?'Tampilkan 5 provinsi':'Lihat semua 38 provinsi','', 'link')}</div></section></div>
 ${head('Tiga temuan nasional','APS usia 16–18 · BPS 2026 dan Kemendikdasmen TA 2025/2026',go(1,'Telusuri data'))}
 <div class="trio">
 <article class="card finding"><b>${f(D[q][A]-D[lo][A])} pp</b>Jarak antara ${nameOf(lo)} (${pct(D[lo][A])}) dan ${nameOf(q)} (${pct(D[q][A])}) memperlihatkan rentang yang tidak terlihat pada angka nasional.</article>
 <article class="card finding"><b>${n} provinsi</b>APS berada di bawah angka nasional ${pct(N[A])}. Bandingkan dengan skala penduduk setiap daerah untuk menentukan cakupan kajian.</article>
 <article class="card finding"><b>ρ = ${f(DATA.correlations.dropout_smk_pct,3)}</b>Provinsi dengan tingkat kemiskinan lebih tinggi cenderung memiliki persentase putus sekolah SMK yang lebih tinggi. Hubungan di ${ALL.length} provinsi ini tidak membuktikan penyebab pada siswa.</article></div></div>`
}
