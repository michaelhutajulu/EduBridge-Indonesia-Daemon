"""Generate editable Word submission documents using approved wording and links."""
import json,re,sys
from pathlib import Path
from urllib.parse import urlsplit
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Pt,Cm,RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH as Align
ROOT=Path(__file__).resolve().parents[1]
SUB=ROOT/'competition/submission'
cfg=json.loads((SUB/'submission.json').read_text(encoding='utf-8-sig'))
team=cfg['team']
campus=cfg['campus']
slug='_'.join(re.sub('[^a-zA-Z0-9]','',s) for s in [team,campus])
title='EduBridge Indonesia: Dashboard Analitik dan Sistem Prioritas Pemerataan Akses Pendidikan Menengah di Indonesia Berbasis Data'
T='Times New Roman'
def doc():
    d=Document()
    d.core_properties.author=team
    d.core_properties.title=title
    sec=d.sections[0]
    sec.page_width=Cm(21);sec.page_height=Cm(29.7)
    sec.top_margin=Cm(2.2);sec.bottom_margin=Cm(2.2)
    sec.left_margin=Cm(2.35);sec.right_margin=Cm(2.35)
    for n in ('Normal','Title','Heading 1','Heading 2','Footer'):
        st=d.styles[n]
        st.font.name=T;st.font.size=Pt(12);st.font.color.rgb=RGBColor(0,0,0)
        st.font.bold=n in ('Title','Heading 1','Heading 2')
        pf=st.paragraph_format
        pf.space_after=Pt(5);pf.space_before=Pt(5 if n.startswith('Heading') else 0)
        pf.line_spacing=1.5
        r=st.element.get_or_add_rPr()
        for tag in ['asciiTheme','hAnsiTheme','cstheme','eastAsiaTheme']:
            r.rFonts.attrib.pop(qn('w:'+tag),None)
        for bord in st.element.xpath('./w:pPr/w:pBdr'):
            bord.getparent().remove(bord)
    foot=sec.footer.paragraphs[0]
    foot.alignment=Align.CENTER
    foot.add_run('EduBridge Indonesia     ')
    field=OxmlElement('w:fldSimple');field.set(qn('w:instr'),'PAGE')
    foot._p.append(field)
    return d

def para(d,s,style='Normal',center=False,br=False):
    p=d.add_paragraph(style=style)
    if center:p.alignment=Align.CENTER
    if br:p.paragraph_format.page_break_before=True
    run=p.add_run(s);run.font.name=T;run.font.size=Pt(12)
    return p
def header(d,s,br=False):
    para(d,s,'Heading 1',br=br)
def grid(d,rows,widths):
    tb=d.add_table(rows=0,cols=len(widths))
    tb.autofit=False
    for col,w in zip(tb.columns,widths):col.width=Cm(w)
    borders=OxmlElement('w:tblBorders')
    for edge in ['top','bottom','left','right','insideH','insideV']:
        e=OxmlElement('w:'+edge)
        for k,v in [('val','single'),('sz','4'),('color','B9B9B9')]:e.set(qn('w:'+k),v)
        borders.append(e)
    tb._tbl.tblPr.append(borders)
    for i,items in enumerate(rows):
        row=tb.add_row()
        if not i:row._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
        for cell,w,s in zip(row.cells,widths,items):
            cell.width=Cm(w)
            p=cell.paragraphs[0];p.paragraph_format.space_after=Pt(2);p.paragraph_format.space_before=Pt(2)
            r=p.add_run(s);r.bold=not i;r.font.name=T;r.font.size=Pt(12)
    return tb

def summary():
    d=doc()
    para(d,title,'Title',True)
    para(d,f'Tim {team}, {campus}',center=True)
    header(d,'Pertanyaan yang kami ajukan')
    para(d,'Di provinsi mana penelaahan akses pendidikan menengah perlu dimulai? Dua daerah dengan partisipasi rendah dapat memerlukan tindak lanjut berbeda. Di satu wilayah, dinas perlu memeriksa jangkauan sekolah. Di wilayah lain, sekolah perlu menelusuri alasan siswa keluar. Kami merancang EduBridge untuk membedakan kedua kebutuhan ini.')
    header(d,'Sumber dan cakupan data')
    para(d,'Kami memadankan 38 provinsi dalam 75 kolom, termasuk kolom pemeriksaan silang. BPS menyediakan Angka Partisipasi Sekolah (APS), rata-rata lama sekolah penduduk usia 15 tahun ke atas, rasio APM menurut gender pada 2026, serta kemiskinan Maret 2026 dari Tabel 8 Berita Resmi Statistik No. 80/08/Th. XXIX.')
    para(d,'Kami menggunakan persentase putus sekolah, Statistik SMA dan SMK, serta Ikhtisar Data Pendidikan Kemendikdasmen tahun ajaran 2025/2026. Jumlah guru cocok pada 76 pasangan wilayah dan jenjang. Rapor Pendidikan 2025 memberi konteks literasi dan numerasi. Publikasi APK dan APM SM sederajat memuat populasi usia 16–18 dari Dukcapil 2025.')
    header(d,'Cara membaca dashboard')
    para(d,'Peta menampilkan perbedaan antarprovinsi. Diagram sebar membandingkan APS dengan jumlah remaja atau kemiskinan. Profil menyandingkan dua provinsi dengan acuan yang sesuai. Di Pusat Prioritas, pengguna dapat mengubah bobot dan membaca kontribusi setiap indikator.')
    para(d,'APS mencakup penduduk yang bersekolah pada jenjang mana pun. Selisih APS antarkelompok umur tidak mengikuti perjalanan siswa yang sama. Karena tahun dan cakupan berbeda, kami tidak menaksir jumlah remaja di luar sekolah dari populasi 2025 dan APS 2026.')
    header(d,'Ketimpangan partisipasi dan skala layanan',True)
    para(d,'Pada 2026, APS nasional usia 13–15 tahun mencapai 96,37% dan usia 16–18 tahun mencapai 77,91%. Selisihnya 18,46 poin persentase. Untuk kelompok 16–18 tahun, rentang antara Papua Tengah (44,69%) dan DI Yogyakarta (92,67%) mencapai 47,98 poin.')
    para(d,'Sebanyak 23 provinsi berada di bawah APS nasional. Di antaranya, 12 memiliki populasi remaja di atas median provinsi. Jawa Barat memiliki 2.344.224 penduduk usia 16–18 tahun pada 2025 dan APS 75,89% pada 2026. Jangkauan layanan di wilayah ini patut diperiksa meski selisih APS dari angka nasional hanya 2,02 poin.')
    header(d,'Mengapa urutan prioritas dapat berubah')
    para(d,'Kami mengubah tiga indikator ke skala 0–100 dengan mengurangi nilai minimum lalu membagi hasilnya dengan rentang 38 provinsi dan mengalikan 100. Kami menjumlahkan kontribusi kesenjangan akses (100 − APS), putus sekolah per jenjang, dan kemiskinan. Bobot dasar 60%, 25%, dan 15% mengutamakan akses. Bobot merupakan asumsi untuk menelaah pilihan kebijakan.')
    para(d,'Papua Tengah memiliki APS terendah. Namun, putus sekolah SMA di Papua Pegunungan mencapai 1,329%, dibanding 0,040% di Papua Tengah. Kontribusi retensi sebesar 25,00 poin menempatkan Papua Pegunungan pada urutan pertama dengan skor 89,38.')
    grid(d,[['Provinsi','Dasar','Fokus akses','Fokus retensi'],['Papua Pegunungan','1','1','1'],['Papua Tengah','2','2','2'],['Papua','16','31','8']],[5.5,2.5,3.9,4.4])
    para(d,'Tabel menunjukkan peringkat SMA. Bobot akses, retensi, dan kemiskinan berturut-turut adalah 60/25/15, 80/20/0, dan 40/40/20. Posisi lebih kecil berarti dikaji lebih awal. Peringkat Provinsi Papua bergeser 23 posisi antara dua skenario terakhir.')
    header(d,'Ketahanan hasil dan batas penafsiran',True)
    para(d,'Papua Pegunungan, Papua Tengah, Papua Selatan, dan Gorontalo selalu masuk lima besar pada tiga skenario, baik untuk SMA maupun SMK. Saat kami mengganti normalisasi min–maks dengan persentil pada bobot dasar, empat dari lima wilayah teratas bertahan di setiap jenjang. Anggota kelompok dan urutannya tetap perlu diperiksa ketika metode berubah.')
    para(d,'Pada 38 provinsi, korelasi peringkat Spearman antara kemiskinan dan putus sekolah SMK mencapai 0,652. Dua indikator ini dapat menangkap kondisi serupa. Hubungan antarwilayah tidak membuktikan sebab siswa keluar. Tanpa dua provinsi dengan APS terendah, korelasi menjadi 0,618. Skor utama tetap memakai seluruh wilayah.')
    header(d,'Tindak lanjut yang kami sarankan')
    para(d,'Di Papua Tengah, dinas pendidikan dan pemerintah desa dapat mencocokkan status sekolah dengan catatan kelulusan, lalu menanyakan waktu tempuh dan biaya perjalanan kepada keluarga. Pantau proporsi kasus yang terverifikasi serta APS pada periode berikutnya.')
    para(d,'Di Papua Pegunungan, kepala sekolah dan guru BK dapat memeriksa pola absensi dan alasan keluar pada SMA dan SMK secara terpisah. Prioritaskan pendampingan berdasarkan hasil verifikasi. Pantau tindak lanjut serta persentase putus sekolah menurut jenjang dan status sekolah.')
    header(d,'Perangkat dan deklarasi bantuan AI')
    para(d,'Kami menggunakan Python, pandas, NumPy, SciPy, Streamlit, JavaScript dan Plotly. Peta mengadaptasi geometri denyherianto (CC BY 4.0) dengan penyesuaian nama dan perbaikan dua geometri. Kami mencantumkan rincian sumber di dashboard.')
    grid(d,[['No.','Tools AI','Tujuan penggunaan','Bagian karya yang terkait'],['1','ChatGPT','Merumuskan pertanyaan, menyiapkan dan memeriksa data','Rancangan, ekstraksi, validasi sumber'],['2','ChatGPT (Codex)','Menganalisis data, menulis dan menguji kode, menyusun naskah dan demo','Dashboard, skor, visualisasi, pengujian, ringkasan dan demo']],[1.05,3.05,6.45,5.75])
    return d

def linkdoc(url):
    d=doc()
    para(d,title,'Title',True)
    para(d,f'Tim {team}, {campus}',center=True)
    header(d,'Akses dashboard')
    if url:
        p=d.add_paragraph()
        rel=p.part.relate_to(url,RT.HYPERLINK,is_external=True)
        a=OxmlElement('w:hyperlink');a.set(qn('r:id'),rel)
        run=p.add_run(url);run.underline=True;run.font.name=T;run.font.size=Pt(12)
        a.append(run._r);p._p.append(a)
    else:
        para(d,'DRAF UNTUK TIM. Tautan publik belum tersedia. Jangan kirim berkas ini.','Heading 2')
    header(d,'Jalur penelusuran')
    para(d,'Pilih provinsi pada peta, lalu buka profil untuk melihat partisipasi sekolah dan retensi siswa. Gunakan Pusat Prioritas untuk membandingkan perubahan peringkat SMA dan SMK ketika bobot indikator berubah.')
    para(d,'Sumber, definisi dan metode tersedia melalui tombol Metode & data. Pengguna dapat mengunduh tabel wilayah dan rincian skor dalam format CSV.')
    return d

if __name__=='__main__':
    url=cfg['dashboard_url'].strip()
    if url:
        u=urlsplit(url)
        if u.scheme!='https' or not u.hostname or '.' not in u.hostname or u.username or u.password or any(ch.isspace() for ch in url):
            raise SystemExit('Gunakan tautan HTTPS publik yang valid tanpa kredensial.')
    folder=SUB/'drafts'
    folder.mkdir(exist_ok=True)
    summary().save(folder/f'RINGKASAN_{slug}.docx')
    name=('' if url else 'DRAF_')+'DASHBOARD_'+slug+'.docx'
    linkdoc(url).save(folder/name)
    print('Dokumen Word tersimpan di competition/submission/drafts. Periksa PDF dan akses publik sebelum pengumpulan.')
