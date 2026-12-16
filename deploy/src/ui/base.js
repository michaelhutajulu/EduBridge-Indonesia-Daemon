const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
const D=DATA.rows,N=DATA.nat,M=DATA.med, ALL=Object.keys(D), A='aps_16_18_pct', P='poverty_mar_2026_pct', U='population_16_18_2025_count';
const icons={
 home:'M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z',
 explore:'M3 3v18h18M7 16l5-6 4 3 5-8M17 5h4v4',pin:'M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 1 1 16 0M15 10a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
 target:'M21 12a9 9 0 1 1-9-9M17 12a5 5 0 1 1-5-5M12 12l9-9m-4 0v4h4',
 book:'M12 6C8 3 5 4 2 4v15q6-1 10 2 4-3 10-2V4q-6-1-10 2v15',
 download:'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',cap:'m2 9 10-5 10 5-10 5zM6 12v5q6 5 12 0v-5M22 9v7',
 users:'M15 20v-2a4 4 0 0 0-4-4H7a4 4 0 0 0-4 4v2M13 7a4 4 0 1 1-8 0 4 4 0 1 1 8 0M17 9h5',
 gap:'M4 7h16m-4-4 4 4-4 4M20 17H4m4 4-4-4 4-4',map:'M2 5l7-2 6 2 7-2v16l-7 2-6-2-7 2zM9 3v16M15 5v16',
 arrow:'M4 12h16m-6-6 6 6-6 6',close:'M5 5l14 14M5 19 19 5',plus:'M12 4v16M4 12h16',minus:'M4 12h16',
 reset:'M3 4v6h6M3 10a9 9 0 1 1 2 8',filter:'M3 6h4m4 0h10M3 18h10m4 0h4M7 4h4v4H7zM13 16h4v4h-4z',
 school:'M3 21h18M5 21V9l7-5 7 5v12M10 21v-6h4v6M12 9v2',chart:'M4 21V10h4v11zM10 21V3h4v18zM16 21V7h4v14z'
};
function ic(n){return `<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${icons[n]}"/></svg>`}
const esc=v=>String(v).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const nameOf=p=>p.split(' ').map(s=>['DKI','DI'].includes(s)?s:s[0]+s.slice(1).toLowerCase()).join(' ');
const f=(v,n=2)=>v==null||!Number.isFinite(+v)?'N/A':(+v).toLocaleString('id-ID',{maximumFractionDigits:n,minimumFractionDigits:n});
const pct=(v,n=2)=>v==null?'N/A':f(v,n)+'%';
const delta=v=>(v>0?'+':'')+f(v);
const sorted=(k,keys=ALL)=>[...keys].sort((a,b)=>D[a][k]-D[b][k]||a.localeCompare(b));
const field=t=>'dropout_'+t.toLowerCase()+'_pct';
const S={page:0,p:sorted(A)[0],t:'SMA',metric:A,order:1,expanded:false,subset:[...ALL],compare:'',zoom:1,
         w:[60,25,15],sortKey:'aps',dir:1,rFilter:'',view:'skala',limit:'all'};
const logo=`<svg width="41" height="41" viewBox="0 0 44 44" aria-hidden="true"><rect width="44" height="44" rx="12" fill="#00796e"/><circle cx="22" cy="12" r="4" fill="#ffcd79"/><path d="M7 14q9 0 15 6 6-6 15-6v14q-8 0-15 6-7-6-15-6z" fill="white"/><path d="M10 19q7 0 12 5 5-5 12-5M10 24q7 0 12 5 5-5 12-5M22 20v13" fill="none" stroke="#00796e" stroke-width="1.9"/></svg>`;
const credit=`Peta adaptasi <a href="https://github.com/denyherianto/indonesia-geojson-topojson-maps-with-38-provinces" target="_blank" rel="noopener">denyherianto</a> · <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a> · Nama diselaraskan dan dua geometri diperbaiki. Batas indikatif.`;
const sources='BPS 2026 · Kemendikdasmen 2025/2026 · Dukcapil 2025';
function btn(act,label,icon='',cls='btn'){return `<button data-act="${act}" class="${cls}">${icon?ic(icon):''}${label}</button>`}
const go=(n,label,cls='link')=>`<button class="${cls}" data-page="${n}">${label} ${ic('arrow')}</button>`;
const choices=(id,items,val)=>`<div class="options">${items.map(([v,label])=>`<button class="opt ${v===val?'on':''}" data-group="${id}" data-val="${v}" aria-pressed="${v===val}">${label}</button>`).join('')}</div>`;
const types=()=>choices('t',[['SMA','SMA'],['SMK','SMK']],S.t);
const select=(id,values,sel,label)=>`<select id="${id}" aria-label="${label}">${values.map(([v,l])=>`<option value="${esc(v)}" ${v===sel?'selected':''}>${esc(l)}</option>`).join('')}</select>`;
const pv=(id='province',sel=S.p,optional=false)=>select(id,[...(optional?[['','Tanpa pembanding']]:[]),...ALL.filter(p=>!optional||p!==S.p).map(p=>[p,nameOf(p)])],sel,optional?'Provinsi pembanding':'Pilih provinsi');
const kpi=(label,val,note,icon)=>`<article class="kpi"><div class="ico">${ic(icon)}</div><div class="label">${label}</div><div class="value">${val}</div><small>${note}</small></article>`;
const heading=(title,desc,actions='')=>`<div class="heading row"><div><h1>${title}</h1><p>${desc}</p></div>${actions}</div>`;
const head=(title,sub,extra='')=>`<div class="row"><div><h2>${title}</h2><p class="sub">${sub}</p></div>${extra}</div>`;
function showDialog(title,html){
 const el=$('#modal');el.innerHTML=`<div class="dialogHead row"><h2>${title}</h2><button aria-label="Tutup" class="square" data-act="close">${ic('close')}</button></div><div class="dialogBody">${html}</div>`;
 el.showModal();el.scrollTop=0;
}
function table(headers,rows){
 return `<div class="scroll" role="region" aria-label="Tabel data, geser untuk kolom berikutnya" tabindex="0"><table><thead><tr>${headers.map(h=>'<th scope="col">'+h+'</th>').join('')}</tr></thead><tbody>${rows.map(r=>`<tr class="${r.id===S.p?'sel':''}">${r.cells.map(c=>'<td>'+c+'</td>').join('')}</tr>`).join('')}</tbody></table></div>`;
}
const provLink=(p,target=2)=>`<button data-pick="${esc(p)}" data-target="${target}">${nameOf(p)}</button>`;
function csv(name,rows){
 const enc=v=>{let s=String(v??'');if(typeof v==='string'&&/^[\s]*[=+@-]/.test(s))s="'"+s;
 return '"'+s.replaceAll('"','""')+'"'};
 const body=rows.map(row=>row.map(enc).join(',')).join('\r\n');
 const a=document.createElement('a');a.download='EduBridge_'+name+'.csv';a.href=URL.createObjectURL(new Blob(['\ufeff'+body],{type:'text/csv;charset=utf-8'}));document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),3000)
}
function exportRows(keys,title){
 if(!keys.length)return;
 const cols=Object.keys(D[keys[0]]).filter(k=>!['SMA','SMK'].includes(k));
 csv(title,[['province',...cols],...keys.map(p=>[p,...cols.map(k=>D[p][k])])])
}
function ageChart(p='',compare=''){
 const ages=['7_12','13_15','16_18','19_23'];
 return `<div class="pad">${ages.map(s=>{
 const k='aps_'+s+'_pct',v=p?D[p][k]:N[k];
 return `<div class="rank"><span>${s.replace('_','–')} tahun</span><div class="track"><i style="width:${v}%;background:${s==='16_18'?'#006f68':'#81c9bd'}"></i></div><b>${pct(v)}</b></div>`
 }).join('')}</div>`
}
function recs(){
 const rec=D[S.p][S.t].actions;
 return `<section class="stack"><div>${head('Apa yang perlu dikaji di '+nameOf(S.p)+'?',S.t+' · APS dan kemiskinan memakai angka nasional. Retensi dan rasio siswa per guru memakai median 38 provinsi. Pastikan kondisi setempat sebelum bertindak.')}</div><div class="recs">${rec.map(([title,why,who,action,kpi])=>`<article class="rec"><h3>${title}</h3><p class="why">${why}</p><p><b>${who}.</b> ${action}</p><small><b>Pantau</b> · ${kpi}</small></article>`).join('')}</div></section>`
}
function methodology(){
 showDialog('Sumber dan metode',`<h3>Cakupan data</h3><p>Kami memadankan nama 38 provinsi dalam satu tabel berisi 75 kolom, termasuk kolom pemeriksaan silang. Angka Indonesia berasal dari tabel nasional. Luar Negeri tidak masuk peringkat.</p>
 <h3>Partisipasi dan ekonomi</h3><p>BPS, Angka Partisipasi Sekolah (APS) menurut provinsi dan kelompok umur 2026. APS mencakup sekolah di semua jenjang. Komplemen APS juga mencakup mereka yang sudah lulus. Selisih usia tidak mengikuti anak yang sama. Satu pp berarti satu poin persentase.</p>
 <p>BPS 2026, Rata-rata Lama Sekolah usia 15+ dan Rasio APM Perempuan/Laki-laki menurut jenjang × 100. Nilai 100 berarti setara. Rasio pendidikan tinggi Papua Selatan tidak tersedia.</p>
 <p>BPS, Profil Kemiskinan di Indonesia, Maret 2026. BRS 80/08/Th. XXIX, Tabel 8 halaman 11, perkotaan dan perdesaan. Korelasi Spearman memakai peringkat rata-rata untuk nilai seri. Hubungan antarprovinsi tidak menetapkan penyebab maupun risiko individu.</p>
 <h3>Sekolah dan sumber daya</h3><p>Kemendikdasmen, Persentase Angka Putus Sekolah SMA/SMK dan Jumlah Guru TA 2025/2026. Kami mempertahankan persentase publikasi. Pembagian hitungan putus sekolah dengan jumlah siswa saat pendataan menghasilkan sedikit perbedaan. Persentase SMA dan SMK disajikan terpisah.</p>
 <p>Statistik SMA dan SMK 2025/2026, tabel 1.1.2 dan 1.10.2. Pembanding rasio 38 provinsi menggunakan jumlah seluruh siswa dibagi jumlah guru saja. Ikhtisar Data Pendidikan tabel 5 dan 6 dipakai untuk pemeriksaan silang. Rapor Pendidikan 2025 A.1 dan A.2 mempertahankan kategori sumber.</p>
 <p>APK dan APM SM Sederajat, halaman cetak ii dan 4. Dukcapil 2025 dan Dapodik/EMIS per 30 November 2025. APK mencakup semua usia dan dapat melampaui 100%. APM hanya menghitung siswa usia 16–18 pada jenjang tersebut. Untuk DKI terdapat perbedaan 1.149 siswa SMA dan 243 SMK antarpublikasi. Kami mengambil rasio dari statistik tiap jenjang. Kami tidak mengalikan populasi 2025 dengan APS 2026 untuk menghitung remaja yang tidak sekolah.</p>
 <h3>Skor kajian 0–100</h3><p>Kami menghitung 100 − APS, putus sekolah per jenjang, dan persentase penduduk miskin. Setiap nilai kami kurangi dengan minimum, bagi dengan rentang seluruh 38 provinsi, lalu kalikan 100. Komponen konstan bernilai nol. Jumlah kontribusi berbobot menentukan skor. Nilai sama mendapat posisi sama, misalnya 1, 1, 3.</p>
 <p>Bobot dasar 60/25/15 menekankan akses. Ketiga pilihan bobot merupakan asumsi kajian. Nilai ekstrem dapat menekan skor wilayah lain. Kemiskinan dan putus sekolah berkorelasi sehingga satu pola dapat terhitung dua kali. Uji persentil memakai 100 × (peringkat rata-rata − 1) / 37. Peringkat hanya membantu memilih kajian lanjutan.</p>
 <h3>Geometri dan ekspor</h3><p>${credit} Geometri Papua Barat dan Maluku diperbaiki. Kode 91 dan 92 berulang sehingga kami memakai nama kanonik.</p><p>CSV memakai koma sebagai pemisah kolom dan titik desimal. Ekspor prioritas memuat semua bobot dan kontribusi. Tim Daemon, Institut Teknologi Del.</p>`)
}
