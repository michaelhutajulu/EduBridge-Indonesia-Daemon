const presets=[[60,25,15],[80,20,0],[40,40,20]],wNames=['Akses','Retensi','Kemiskinan'],hues=['#00796e','#486bb5','#d38a37'];
const weightOK=w=>w.length===3&&w.every(n=>Number.isInteger(n)&&n>=0)&&w.reduce((a,b)=>a+b,0)===100;
function ranking(school,w){
 if(!weightOK(w))return [];
 const result=ALL.map(p=>{
  const z=D[p][school],c=z.components.map((x,i)=>x*w[i]/100);
  return {p,c,sens:z.sensitivity,score:Math.round(c.reduce((a,b)=>a+b,0)*1e10)/1e10}
 }).sort((a,b)=>b.score-a.score||a.p.localeCompare(b.p));
 result.forEach((r,i)=>r.rank=i&&r.score===result[i-1].score?result[i-1].rank:i+1);
 return result
}
function visibleRanks(rows){
 return rows.filter(r=>(!S.rFilter||r.p===S.rFilter)&&(S.limit==='all'||r.rank<=+S.limit))
}
function priority(){
 const preset=presets.findIndex(w=>w.every((v,i)=>v===S.w[i]));
 return heading('Pusat prioritas','Uji bagaimana pilihan bobot mengubah urutan kajian untuk 38 provinsi.',types())+
 `<div class="stack"><section class="card">
 ${head('Bobot indikator','Pilih skenario atau masukkan persentase sendiri.',choices('preset',[[0,'Dasar'],[1,'Fokus akses'],[2,'Fokus retensi']],preset))}
 <div class="weightGrid">${wNames.map((n,i)=>`<div><div class="rangeLine"><label for="num${i}"><i class="swatch" style="background:${hues[i]}"></i>${n} (%)</label><input id="num${i}" type="number" min="0" max="100" step="1" value="${S.w[i]??''}" data-weight="${i}"/></div><input type="range" id="slide${i}" min="0" max="100" step="1" value="${S.w[i]??0}" data-weight="${i}" aria-label="Geser bobot ${n}" style="accent-color:${hues[i]}"/></div>`).join('')}</div>
 <div class="row"><span id="total" role="status"></span>${btn('base','Pulihkan bobot dasar','reset','link')}</div>
 <p class="note">Akses memakai 100 − APS usia 16–18 BPS 2026, retensi memakai putus sekolah ${S.t} 2025/2026, dan kemiskinan memakai BPS Maret 2026. Skala min–maks tetap mencakup 38 provinsi. Skor 0–100 mengarahkan kajian, tanpa menetapkan alokasi atau peluang putus sekolah.</p></section>
 <div id="result" class="stack"></div></div>`
}
function tally(){
 const total=S.w.reduce((a,b)=>a+(b??0),0),pass=weightOK(S.w);
 $('#total').innerHTML=pass?'<strong class="teal">Total 100%</strong>':`<b class="orange">Total ${f(total)}% · Gunakan bilangan bulat nonnegatif dengan jumlah 100%.</b>`;
 if(!pass){$('#result').innerHTML='<div class="warn">Skor dan unduhan ditangguhkan sampai ketiga bobot valid.</div>';return}
 const all=ranking(S.t,S.w),q=all.find(r=>r.p===S.p),d=D[q.p],sens=q.sens;
 const common=all.filter(r=>r.sens.stabil_top5).sort((a,b)=>a.sens.baseline-b.sens.baseline);
 const overlap=all.filter(r=>r.rank<=5&&r.sens.baseline<=5).length;
 const spread=all.slice().sort((a,b)=>(b.sens.max-b.sens.min)-(a.sens.max-a.sens.min)||a.p.localeCompare(b.p))[0];
 const base5=all.filter(r=>r.sens.baseline<=5).length;
 const points=[pct(100-d[A]),pct(d[field(S.t)],3),pct(d[P])];
 $('#result').innerHTML=`<section class="card">
 ${head('Mengapa provinsi ini diprioritaskan?',S.t+' · Bandingkan skor aktif dengan bobot dasar 60/25/15.',pv())}
 <div class="duo pad"><div><div class="row statline"><div><small>Peringkat aktif</small><div class="stat"><b>${q.rank}</b> / 38</div></div><div><small>Skor relatif</small><div class="stat teal"><b>${f(q.score)}</b></div></div><div><small>Dari posisi dasar</small><div class="stat"><b>${q.rank===sens.baseline?'Tetap':(q.rank<sens.baseline?'↑ ':'↓ ')+Math.abs(q.rank-sens.baseline)}</b></div></div></div>
 <p class="small">Kontribusi terhadap skor dari maksimum 100 poin</p>
 <div class="contributions">${q.c.map((n,i)=>`<i style="width:${n}%;background:${hues[i]}"></i>`).join('')}</div>
 <div class="barParts">${q.c.map((n,i)=>`<span><i class="swatch" style="background:${hues[i]}"></i>${wNames[i]} <b>${f(n)}</b></span>`).join('')}</div></div>
 <div>${table(['Indikator','Asli','Skala 0–100','Bobot','Poin'],wNames.map((name,i)=>({cells:[name,points[i],f(d[S.t].components[i]),S.w[i]+'%',f(q.c[i])]})))}<p class="note">Peringkat dihitung sebelum pembulatan tampilan. Bobot adalah asumsi pengkajian.</p></div></div></section>
 <section class="card">${head('Peringkat dan sensitivitas','Peringkat lebih kecil berarti lebih dahulu ditelaah. Angka Δ = aktif dikurangi dasar.',btn('exportRank','Unduh peringkat','download'))}
 <div class="callout pad"><strong>${overlap} dari ${base5} wilayah</strong> teratas pada bobot dasar tetap masuk lima besar pada bobot aktif. Di ketiga skenario bawaan, ${common.map(r=>nameOf(r.p)).join(', ')} selalu masuk lima besar.</div>
 <p class="pad small">Perubahan terbesar di antara tiga skenario terjadi di <strong>${nameOf(spread.p)}</strong>, dari urutan ${spread.sens.min} hingga ${spread.sens.max}. Pilih nama provinsi pada tabel untuk memeriksa kontribusinya.</p>
 <div class="flex tools pad">${select('rFilter',[['','Semua provinsi'],...ALL.map(p=>[p,nameOf(p)])],S.rFilter,'Saring peringkat') }
 ${choices('limit',[['all','Semua'],['5','5 teratas'],['10','10 teratas']],S.limit)}${btn('clearRank','Hapus filter','reset','link')}</div>
 <div id="ranking">${rankTable(all)}</div>
 <p class="note">Dasar 60/25/15 · Fokus akses 80/20/0 · Fokus retensi 40/40/20. Rentang mencakup ketiganya. Kolom persentil menguji urutan dengan bobot dasar, tetapi mengganti jarak nilai dengan jarak peringkat. Filter hanya membatasi tampilan dan ekspor.</p>
 <details><summary>Cara membaca hasil</summary><p class="pad">Skor tinggi menunjukkan kombinasi indikator yang layak dikaji. Rumus setiap komponen adalah (nilai − minimum) / (maksimum − minimum) × 100. Komponen konstan bernilai 0. Skor adalah jumlah nilai skala dikali proporsi bobot. Nilai ekstrem berpengaruh pada jarak skor dan indikator yang berkorelasi dapat mengulang informasi. Gunakan tabel persentil untuk memeriksa kepekaan metode.</p></details>
 </section>${recs()}`;
 $('[data-act=exportRank]').disabled=!visibleRanks(all).length
}
function rankTable(all){
 const rows=visibleRanks(all);
 if(!rows.length)return '<p class="empty">Tidak ada provinsi yang memenuhi kedua filter. Hapus filter untuk melihat semua peringkat.</p>';
 return table(['Provinsi','Aktif','Skor','Δ','Dasar','Akses','Retensi','Rentang','Persentil'],rows.map(r=>{
 const b=r.sens,diff=r.rank-b.baseline;return {id:r.p,cells:[provLink(r.p,3),'<b>'+r.rank+'</b>',f(r.score),diff>0?'+'+diff:diff,b.baseline,b.access_only_emphasis,b.retention_emphasis,b.min+'–'+b.max,b.persentil]}
 }))
}
function exportRank(){
 const rows=visibleRanks(ranking(S.t,S.w));if(!rows.length)return;
 csv('prioritas_'+S.t,[['province','jenjang','100_minus_APS_2026_pct','putus_2025_26_pct','miskin_mar_2026_pct','bobot_akses','bobot_retensi','bobot_kemiskinan','n_akses','n_retensi','n_kemiskinan','poin_akses','poin_retensi','poin_kemiskinan','skor','peringkat','delta_dari_dasar','dasar','akses','retensi','min','max','persentil_dasar'],...rows.map(r=>{
 const d=D[r.p],s=r.sens;
 return [r.p,S.t,100-d[A],d[field(S.t)],d[P],...S.w,...d[S.t].components,...r.c,r.score,r.rank,r.rank-s.baseline,s.baseline,s.access_only_emphasis,s.retention_emphasis,s.min,s.max,s.persentil]
 })])
}
