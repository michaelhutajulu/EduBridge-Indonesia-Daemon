function detail(){
 const p=S.p,d=D[p],c=S.compare,keys=c?[p,c]:[p],t=S.t,l=t.toLowerCase(),drop=field(t),k=l+'_students_per_teacher',ref=DATA.ref[t];
 const rows=(items)=>table(['Indikator',...keys.map(nameOf),'Acuan'],items.map(([title,key,base,fmt=f])=>({cells:[title,...keys.map(i=>fmt(D[i][key])),fmt(base)]})));
 const target=nameOf(p);
 const ratio=delta(d[k]-ref.students_per_teacher);
 return heading('Profil provinsi','Telusuri indikator '+target+' dan bandingkan dengan wilayah lain.',btn('exportProfile','Unduh profil','download'))+`<div class="stack">
 <div class="card flex tools"><label>Provinsi${pv()}</label><label>Bandingkan dengan${pv('compare',c,true)}</label><div class="spacer"></div>${types()}${go(3,'Uji prioritas','btn primary')}</div>
 <div class="kpis">
 ${kpi('APS usia 16–18',pct(d[A]),delta(d[A]-N[A])+' pp dari nasional · 2026','cap')}
 ${kpi('Putus sekolah '+t,pct(d[drop],3),'Median '+pct(M[drop],3)+' · 2025/2026','school')}
 ${kpi('Siswa per guru '+t,f(d[k]),ratio+' dari rasio 38 wilayah · 2025/2026','users')}
 ${kpi('Penduduk miskin',pct(d[P]),delta(d[P]-N[P])+' pp dari nasional · Maret 2026','chart')}</div>
 <div class="duo"><section class="card">${head('Siapa yang masih bersekolah?',target+' · Angka Partisipasi Sekolah · BPS 2026')}
 ${ageChart(p)}
 ${rows([...['7_12','13_15','16_18','19_23'].map(age=>['APS '+age.replace('_','–'),'aps_'+age+'_pct',N['aps_'+age+'_pct'],pct]),['RLS 15+ (tahun)','rls_15plus_years',N.rls_15plus_years],['Miskin Maret',P,N[P],pct]])}
 <p class="note">Acuan nasional BPS. Rata-rata lama sekolah (RLS) memakai penduduk berumur minimal 15 tahun.</p></section>
 <section class="card">${head('Retensi dan sumber daya',t+' · Kemendikdasmen TA 2025/2026')}
 ${rows([['Putus sekolah',drop,M[drop],v=>pct(v,3)],...['negeri','swasta'].map(s=>['Putus · '+s,'dropout_'+l+'_'+s+'_pct',M['dropout_'+l+'_'+s+'_pct'],v=>pct(v,3)]),...['student','teacher','school','class_group'].map((s,i)=>[['Siswa','Guru','Sekolah','Rombongan belajar'][i],l+'_'+s+'_count',ref[s+'_count'],v=>f(v,0)]),['Siswa per guru',k,ref.students_per_teacher]])}
 <p class="note">Acuan putus sekolah memakai median provinsi. Hitungan memakai total 38 provinsi tanpa Luar Negeri. Rasio membagi seluruh siswa dengan seluruh guru saja. Rasio agregat tidak mengukur beban mengajar atau kekurangan guru.</p></section></div>
 <div class="duo"><section class="card">${head('Partisipasi sesuai jenjang','SM sederajat · Dapodik dan EMIS 2025/2026 · Dukcapil 2025')}
 ${rows([['Penduduk 16–18',U,DATA.age[U],v=>f(v,0)],['APM','apm_sm_admin_2025_26_pct',DATA.age.apm_sm_admin_2025_26_pct,pct],['APK','apk_sm_admin_2025_26_pct',DATA.age.apk_sm_admin_2025_26_pct,pct]])}
 <p class="note">Acuan nasional publikasi APK/APM. APM menghitung peserta usia 16–18 pada jenjang SM sederajat. APK mencakup semua umur dan bisa melampaui 100%. Data ini tidak mengukur jumlah anak di luar sekolah.</p>
 ${keys.includes('DKI JAKARTA')?'<p class="callout pad">Cakupan DKI berbeda pada tabel APK/APM dan statistik sekolah. Lihat catatan metode sebelum membandingkan jumlah.</p>':''}
 </section><section class="card">${head('Kesetaraan partisipasi','Rasio APM perempuan terhadap laki-laki × 100 · BPS 2026')}
 ${rows(['sd','smp','sm','pt'].map((s,i)=>[['SD','SMP','SM','Perguruan tinggi'][i],'apm_gender_ratio_'+s,N['apm_gender_ratio_'+s],genderBar]))}
 <p class="note">Acuan nasional BPS. Garis tengah menandai paritas 100. Titik di kanan menunjukkan rasio di atas 100. N/A berarti sumber tidak menyediakan nilai.</p></section></div>
 <section class="card">${head('Capaian pembelajaran','Rapor Pendidikan 2025 · Sekolah umum negeri dan swasta · Label dan arah perubahan dari sumber')}
 ${table(['Wilayah','Jenjang','Literasi A.1','Perubahan','Numerasi A.2','Perubahan'],keys.flatMap(p=>['SMA','SMK'].map(t=>{const q=D[p][t].quality;return {cells:[nameOf(p),t,q.literacy_label_2025,q.literacy_change_label,q.numeracy_label_2025,q.numeracy_change_label]}})))}</section>
 ${recs()}</div>`
}
function genderBar(v){
 if(v==null)return 'N/A';
 const lim=Math.max(10,Math.ceil(Math.max(...[...ALL.map(p=>D[p]),N].flatMap(x=>['sd','smp','sm','pt'].map(k=>Math.abs((x['apm_gender_ratio_'+k]??100)-100))))/10)*10);
 const pos=50+(v-100)/lim*50;
 return `${f(v)}<div class="parity" aria-hidden="true" title="Tengah = paritas 100, skala ${100-lim} hingga ${100+lim}"><span style="left:${pos}%"></span></div>`
}
