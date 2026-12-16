"""Record an actual Chromium session with Playwright, then encode H.264 with open captions.
Requires Playwright, Chromium and FFmpeg with libass/libx264. No network or user data.
"""
from pathlib import Path
from playwright.sync_api import sync_playwright
from tempfile import TemporaryDirectory
from time import monotonic
import subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'competition/submission/video'
scenes=[
 ('Ringkasan nasional','Kami memetakan akses pendidikan menengah di 38 provinsi.\nWilayah mana yang perlu dikaji lebih dahulu?'),
 ('Sorot Papua Tengah','APS nasional usia 16–18 mencapai 77,91% pada 2026.\nDi Papua Tengah, hanya 44,69% kelompok usia ini yang bersekolah.'),
 ('Gulir ke grafik usia','Selisih partisipasi dua kelompok usia mencapai 18,46 poin persentase.\nAngka ini membandingkan kelompok berbeda, tanpa melacak siswa yang sama.'),
 ('Peta putus sekolah SMK','Kami mengganti indikator ke putus sekolah SMK.\nSetiap jenjang memiliki persentase dan kelompok siswa sendiri.'),
 ('Buka Eksplorasi','Garis vertikal menandai APS nasional. Garis horizontal menandai\nmedian penduduk usia 16–18 tahun dari 38 provinsi.'),
 ('Sorot titik Jawa Barat','Jawa Barat memiliki lebih dari 2,34 juta penduduk usia 16–18 pada 2025.\nAPS 2026 sebesar 75,89%. Kedua sumber berbeda periode.'),
 ('Pilih SMK','Korelasi kemiskinan dengan putus sekolah SMK mencapai 0,652.\nHubungan antarprovinsi ini perlu ditelusuri di tingkat sekolah.'),
 ('Buka filter wilayah','Kami mempersempit perbandingan ke wilayah Papua.\nFilter mengubah kelompok yang terlihat, sementara acuan nasional tetap.'),
 ('Terapkan pilihan','Setiap titik mewakili satu provinsi. Korelasi ikut berubah\nketika wilayah yang dipilih berubah. Periksa juga jumlah pengamatan.'),
 ('Buka profil Papua Pegunungan','Di Papua Pegunungan, persentase putus sekolah SMK mencapai 2,268%.\nTabel memisahkan sekolah negeri dan swasta.'),
 ('Bandingkan dengan Papua Tengah','Kami membandingkan dua provinsi dengan APS rendah.\nRasio siswa per guru hanya memberi konteks distribusi tenaga pendidik.'),
 ('Gulir ke rekomendasi','Kami mengusulkan penelusuran hambatan akses dan alasan siswa keluar.\nSetiap usulan mencantumkan pelaksana serta indikator pemantauan.'),
 ('Uji prioritas SMK','Bobot dasar memberi 60% pada kesenjangan akses,\n25% pada putus sekolah dan 15% pada kemiskinan.'),
 ('Sorot komponen skor','Papua Pegunungan menempati urutan pertama dengan skor 89,38.\nTabel menunjukkan sumbangan setiap indikator pada skor tersebut.'),
 ('Pilih SMA dan Papua','Urutan sebagian wilayah berubah ketika tujuan kajian bergeser.\nUntuk SMA, Provinsi Papua berada di posisi 16 pada bobot dasar.'),
 ('Aktifkan Fokus akses','Ketika bobot akses menjadi 80%, Papua berada di urutan 31.\nKami tetap menggunakan 38 provinsi sebagai dasar normalisasi.'),
 ('Aktifkan Fokus retensi','Saat retensi mendapat bobot 40%, Papua berada di urutan 8.\nPerubahan ini menunjukkan mengapa asumsi perlu dijelaskan.'),
 ('Lihat tabel dan unduh peringkat','Empat wilayah selalu masuk lima besar dalam ketiga skenario SMA.\nGunakan rincian skor untuk menentukan kajian lapangan berikutnya.')]
def ts(i):
    return f'00:{i//60:02d}:{i%60:02d},000'
def main(exe=None):
    OUT.mkdir(exist_ok=True,parents=True)
    (OUT/'Demo.srt').write_text('\n\n'.join(f'{i+1}\n{ts(i*10)} --> {ts((i+1)*10)}\n{s}' for i,(_,s) in enumerate(scenes))+'\n',encoding='utf8')
    (OUT/'NASKAH.md').write_text('# Demo EduBridge Indonesia oleh Daemon\n\nDurasi 3 menit. Gunakan suara tim bila ingin menambahkan narasi. Video yang disertakan memakai takarir tanpa audio.\n\n'+'\n\n'.join(f'**{ts(i*10)[3:8]}–{ts((i+1)*10)[3:8]}**  {act}\n\n{s.replace(chr(10)," ")}' for i,(act,s) in enumerate(scenes))+'\n',encoding='utf8')
    with TemporaryDirectory() as tmp:
        dest=Path(tmp)
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=exe,headless=True)
            page=b.new_page(viewport=dict(width=1440,height=900))
            page.context.set_offline(True)
            page.set_default_timeout(5000)
            page.goto((ROOT/'EduBridge.html').as_uri())
            page.locator('.land').wait_for()
            page.evaluate('document.fonts.ready')
            frames=[]
            start=monotonic()
            last=None
            def capture():
                nonlocal last
                data=page.screenshot(type="jpeg",quality=93)
                now=round((monotonic()-start)*25)/25
                if data==last or (frames and now<=frames[-1]):return
                (dest/f'{len(frames)}.jpg').write_bytes(data)
                frames.append(now)
                last=data
            click=page.click
            def scroll(y):
                page.evaluate('(v)=>window.scrollTo({top:v,behavior:"smooth"})',y)
            def nav(i):click(f'.nav [data-page="{i}"]')
            def until(t):
                while monotonic()-start<t-.07:
                    capture()
                    page.wait_for_timeout(max(1,min(175,(t-(monotonic()-start))*1000)))
            for i,(desc,_) in enumerate(scenes):
                until(i*10)
                print(i,desc,round(monotonic()-start,1),flush=True)
                if i==1:page.locator('[data-geo="PAPUA TENGAH"]').hover()
                if i==2:page.mouse.move(20,20);scroll(740)
                if i==3:
                    scroll(0);until(31);page.select_option('#metric','dropout_smk_pct')
                    page.locator('[data-geo="PAPUA PEGUNUNGAN"]').hover()
                if i==4:nav(1)
                if i==5:
                    idx=page.evaluate("ALL.indexOf('JAWA BARAT')")
                    page.locator('#scaleChart .point').nth(idx).hover(force=True)
                if i==6:click('[data-val=SMK]')
                if i==7:
                    click('[data-act=regions]');until(72);click('[data-act=none]');page.fill('#query','Papua')
                    for j in range(6):
                        page.locator('.pick:visible input').nth(j).check();capture();page.wait_for_timeout(325)
                if i==8:click('[data-act=apply]')
                if i==9:nav(2);page.select_option('#province','PAPUA PEGUNUNGAN')
                if i==10:page.select_option('#compare','PAPUA TENGAH');scroll(190)
                if i==11:scroll(3000)
                if i==12:scroll(0);until(121);click('main [data-page="3"]')
                if i==13:scroll(355)
                if i==14:
                    scroll(0);until(141);click('[data-val=SMA]');page.select_option('#province','PAPUA')
                    assert '16 / 38' in page.locator('#result').inner_text()
                if i==15:
                    click('[data-group=preset][data-val="1"]')
                    assert '31 / 38' in page.locator('#result').inner_text()
                if i==16:
                    click('[data-group=preset][data-val="2"]')
                    assert '8 / 38' in page.locator('#result').inner_text()
                if i==17:
                    scroll(785);until(175)
                    with page.expect_download():click('[data-act=exportRank]')
            until(180)

            b.close()
        frames[0]=0
        assert len(frames)>15
        (dest/'frames.txt').write_text(''.join(f"file '{i}.jpg'\nduration {max(.04,end-t):.4f}\n" for i,(t,end) in enumerate(zip(frames,frames[1:]+[180])))+f"file '{len(frames)-1}.jpg'\n")
        filters="fps=12,pad=1440:1000:0:0:0x103348,subtitles=Demo.srt:force_style='FontName=DejaVu Sans,FontSize=8,MarginV=4,Outline=0,Shadow=0,Alignment=2'"
        subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',str(dest/'frames.txt'),'-vf',filters,'-pix_fmt','yuv420p','-c:v','libx264','-threads','3','-crf','19','-preset','veryfast','-movflags','+faststart','-t','180','Demo_EduBridge_Daemon.mp4'],cwd=OUT,check=True)
if __name__=='__main__':main(*sys.argv[1:])
