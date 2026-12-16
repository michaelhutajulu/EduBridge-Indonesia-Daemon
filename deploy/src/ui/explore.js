function averageRanks(xs){
 const s=[...xs].sort((a,b)=>a-b);
 return xs.map(x=>(s.indexOf(x)+s.lastIndexOf(x))/2+1);
}
function spearman(xs,ys){
 if(xs.length<3||xs.length!==ys.length)return null;
 const x=averageRanks(xs),y=averageRanks(ys),m=(x.length+1)/2;
 const dot=(a,b)=>a.reduce((t,n,i)=>t+(n-m)*(b[i]-m),0);
 const denom=Math.sqrt(dot(x,x)*dot(y,y));return denom?dot(x,y)/denom:null;
}
function chooseRegions(){
 const tmp=new Set(S.subset);
 showDialog('Pilih wilayah',`<input id="query" class="search" type="search" placeholder="Cari nama provinsi" aria-label="Cari nama provinsi"><div class="row pad">${btn('all','Pilih semua','','link')}${btn('none','Kosongkan','','link')}</div><div class="picker">${ALL.map(p=>`<label class="pick"><input type="checkbox" value="${p}" ${tmp.has(p)?'checked':''}>${nameOf(p)}</label>`).join('')}</div><p id="noresult" hidden>Provinsi tidak ditemukan.</p><div class="row pad"><span id="amount"></span>${btn('apply','Terapkan','', 'btn primary')}</div>`);
 const checks=$$('.picker input');
 function sync(){checks.forEach(c=>c.checked=tmp.has(c.value));$('#amount').textContent=tmp.size+' provinsi dipilih'}
 checks.forEach(c=>c.onchange=()=>{if(c.checked)tmp.add(c.value);else tmp.delete(c.value);sync()});
 $('[data-act=all]').onclick=()=>{ALL.forEach(p=>tmp.add(p));sync()};
 $('[data-act=none]').onclick=()=>{tmp.clear();sync()};
 $('#query').oninput=e=>{checks.forEach(c=>c.parentElement.hidden=!c.value.includes(e.target.value.toUpperCase().trim()));$('#noresult').hidden=checks.some(c=>!c.parentElement.hidden)};
 $('[data-act=apply]').onclick=()=>{S.subset=ALL.filter(p=>tmp.has(p));if(S.subset.length&&!tmp.has(S.p))S.p=S.subset[0];$('#modal').close();render(false)};sync();$('#query').focus()
}
const columns=()=>[['nama','Provinsi'],[A,'APS 16–18 (%)'],[field(S.t),'Putus '+S.t+' (%)'],[P,'Miskin (%)'],[U,'Usia 16–18 (jiwa)'],[S.t.toLowerCase()+'_students_per_teacher','Siswa/guru']];
function selection(){
 const col=columns().some(c=>c[0]===S.sortKey)?S.sortKey:A;
 let keys=col==='nama'?[...S.subset].sort():sorted(col,S.subset);
 return S.dir===1?keys:keys.reverse()
}
function regionTable(){
 const cols=columns(),k=S.sortKey==='aps'?A:S.sortKey;
 return table(cols.map(([x,label])=>`<button data-sort="${x}">${label} ${k===x?(S.dir===1?'↑':'↓'):'↕'}</button>`),
 selection().map(p=>({id:p,cells:[provLink(p),...cols.slice(1).map(([x])=>f(D[p][x],x===U?0:x===field(S.t)?3:2))]})))
}
function explore(){
 const keys=S.subset,t=S.t,drop=field(t);
 const bar=heading('Eksplorasi wilayah','Bandingkan partisipasi dengan besarnya populasi remaja, kemiskinan, dan retensi sekolah.',keys.length?btn('exportFilter','Unduh pilihan','download'):'')+
 `<div class="stack"><section class="card flex tools">${btn('regions','Wilayah ('+keys.length+')','filter')}${types()}<span class="spacer"></span>${btn('reset','Atur ulang','reset','link')}</section>`;
 if(!keys.length)return bar+`<section class="card"><h2>Belum ada provinsi terpilih</h2><p>Pilih setidaknya satu wilayah atau atur ulang untuk melihat seluruh provinsi.</p></section></div>`;
 const pick=k=>keys.map(p=>D[p][k]),corr=spearman(pick(P),pick(A)),cr=spearman(pick(P),pick(drop));
 const low=keys.filter(k=>D[k][A]<N[A]),big=low.filter(k=>D[k][U]>M[U]);
 const top=sorted(drop,keys).reverse(),status=['negeri','swasta'];
 return bar+`<div class="duo"><section class="card">${head('Skala penduduk dan partisipasi','APS 2026 dan penduduk usia 16–18 tahun 2025 · n = '+keys.length)}
 <div class="plot" id="scaleChart"></div>
 <div class="callout"><strong>${big.length} dari ${keys.length} provinsi</strong> berada di bawah APS nasional dan di atas median populasi 38 provinsi.${big.length?' Kelompok ini mencakup '+sorted(U,big).reverse().slice(0,3).map(nameOf).join(', ')+'.':''}</div>
 <p class="note">Garis putus-putus menunjukkan ${pct(N[A])} dan ${f(M[U],1)} jiwa. Sumbu penduduk logaritmik. BPS 2026 dan Dukcapil 2025 berbeda periode. Jumlah remaja yang tidak sekolah tidak dapat diperoleh dari grafik ini.</p></section>
 <section class="card">${head('Kemiskinan dan partisipasi','Penduduk miskin Maret 2026 dan APS usia 16–18 · BPS · n = '+keys.length)}
 <div class="plot" id="povertyChart"></div><div class="callout">${corr==null?'Korelasi perlu minimal tiga wilayah dan dua variabel yang bervariasi.':`<strong>Spearman ρ = ${f(corr,3)}</strong> untuk APS dan kemiskinan. Untuk putus sekolah ${t} dan kemiskinan, ρ = ${f(cr,3)}.`}</div>
 <p class="note">Titik jingga menandai provinsi yang disorot. Pilih titik untuk melihat profil. Korelasi wilayah tidak membuktikan penyebab pada individu. Angka putus sekolah dari Kemendikdasmen TA 2025/2026.</p></section></div>
 ${distribution(keys,t)}<div class="duo"><section class="card">${head('Partisipasi terendah dalam pilihan','APS 16–18 · BPS 2026 · '+Math.min(8,keys.length)+' dari '+keys.length+' wilayah')}
 <div class="rankList">${sorted(A,keys).slice(0,8).map(p=>`<button class="rank" data-pick="${p}" data-target="2"><span>${nameOf(p)}</span><div class="track"><i style="width:${D[p][A]}%"></i></div><b>${pct(D[p][A])}</b></button>`).join('')}</div>
 </section><section class="card">${head('Putus sekolah '+t+' menurut status','Kemendikdasmen TA 2025/2026 · Diurutkan dari persentase total tertinggi')}
 ${table(['Provinsi','Total','Negeri','Swasta'],top.map(p=>({id:p,cells:[provLink(p),pct(D[p][drop],3),...status.map(s=>pct(D[p]['dropout_'+t.toLowerCase()+'_'+s+'_pct'],3))]})))}
 <p class="note">Total mengikuti publikasi. Setiap status memiliki penyebut sendiri.</p></section></div>
 <section class="card">${head('Data wilayah terpilih','Pilih judul kolom untuk mengurutkan. Pilih nama provinsi untuk membuka profil.',btn('exportFilter','Unduh CSV','download'))}
 <div id="regionTable">${regionTable()}</div><p class="note">${sources} · CSV mencakup indikator lintas jenjang untuk provinsi terpilih.</p></section></div>`
}
function scatter(id,xKey,yKey,scale){
 const keys=S.subset;if(!keys.length)return;
 const x=keys.map(p=>D[p][xKey]),y=keys.map(p=>D[p][yKey]),big=scale;
 const text=keys.map((p,i)=>`<b>${nameOf(p)}</b><br>${big?'APS 2026':'Miskin Maret 2026'} · ${pct(x[i])}<br>${big?'Usia 16–18, 2025 · '+f(y[i],0)+' jiwa':'APS 2026 · '+pct(y[i])}`);
 const chart=$(id),style={fixedrange:true,gridcolor:'#e0eaed',zeroline:false,automargin:true,tickfont:{size:11}};
 const tr={type:'scatter',mode:'markers',x,y,customdata:keys,text,hovertemplate:'%{text}<extra></extra>',marker:{size:keys.map(p=>p===S.p?14:10),line:{width:1,color:'white'},color:keys.map(p=>p===S.p?'#da762b':'#007c71'),opacity:.88}};
 const line={color:'#738993',dash:'dot',width:1.2};
 const domain=(k)=>{const s=ALL.map(p=>D[p][k]);return [Math.floor(Math.min(...s))-2,Math.ceil(Math.max(...s))+2]};
 const layout={showlegend:false,dragmode:false,separators:',.',paper_bgcolor:'transparent',plot_bgcolor:'transparent',margin:{t:12,b:42,l:54,r:15},font:{family:'DM, Arial',color:'#3e5867',size:12},hoverlabel:{font:{family:'DM, Arial',size:13},bgcolor:'#15394a',font_color:'white'},
 xaxis:{...style,title:{text:scale?'APS 16–18 (%)':'Penduduk miskin (%)',font:{size:12}},range:domain(xKey)},
 yaxis:{...style,title:{text:scale?'Usia 16–18 (jiwa)':'APS 16–18 (%)',font:{size:12}},range:domain(yKey)},
 shapes:[]};
 if(scale){
  Object.assign(layout.yaxis,{type:'log',range:[4.4,6.5],tickvals:[50000,100000,200000,500000,1000000,2000000],ticktext:['50 rb','100 rb','200 rb','500 rb','1 jt','2 jt']});
  layout.shapes=[{type:'line',x0:N[A],x1:N[A],y0:0,y1:1,yref:'paper',line,layer:'below'},{type:'line',y0:M[U],y1:M[U],x0:0,x1:1,xref:'paper',line,layer:'below'}];
 }
 Plotly.newPlot(chart,[tr],layout,{displayModeBar:false,responsive:true,scrollZoom:false,showLink:false}).then(()=>chart.on('plotly_click',ev=>{const p=ev.points[0].customdata;if(ALL.includes(p)){S.p=p;navigate(2)}}))
}
function distribution(keys,t){
 const results=[['APS 16–18',A],['Kemiskinan',P],['Putus sekolah '+t,field(t)]].map(([label,k])=>{
  const order=sorted(k,keys),values=order.map(p=>D[p][k]);
  const quant=q=>{const z=(values.length-1)*q,i=Math.floor(z);return values[i]+(z-i)*((values[i+1]??values[i])-values[i])};
  const q1=quant(.25),q3=quant(.75),iqr=q3-q1;
  const flagged=order.filter(p=>D[p][k]<q1-1.5*iqr||D[p][k]>q3+1.5*iqr);
  const digits=k===A||k===P?2:3;
  return {cells:[label,...[values[0],q1,quant(.5),q3,values.at(-1),iqr].map(n=>f(n,digits)),keys.length<4?'N/A':flagged.length],flagged,label};
 });
 return `<section class="card"><details id="distribution" style="margin-top:0"><summary>Distribusi dan nilai ekstrem · ${keys.length} provinsi</summary>
 <p class="note">APS 2026, kemiskinan Maret 2026 dan putus sekolah TA 2025/2026. Nilai dalam persen, rentang antarkuartil (IQR) dalam poin persentase. Angka di tabel ini mengikuti pilihan wilayah.</p>
 ${table(['Indikator','Min','Q1','Median','Q3','Maks','IQR','Ekstrem'],results)}
 <p class="note">Nilai di bawah Q1 − 1,5 × IQR atau di atas Q3 + 1,5 × IQR ditandai untuk ditelaah. Semua tetap digunakan. Kelompok kecil sangat peka terhadap satu observasi.</p>
 ${keys.length<4?'<p>Untuk melihat penanda ekstrem, pilih setidaknya empat provinsi.</p>':results.map(r=>`<p><b>${r.label}</b> · ${r.flagged.map(nameOf).join(', ')||'Tidak ada yang ditandai'}</p>`).join('')}</details></section>`
}
