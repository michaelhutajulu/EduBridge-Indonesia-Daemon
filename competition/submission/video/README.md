# Video demo Daemon

`Demo_EduBridge_Daemon.mp4` adalah rekaman penggunaan aplikasi lokal dalam Chromium. Takarir bahasa Indonesia sudah terlihat pada video. Durasi 03.00, format H.264 1440 × 1000. Tidak ada audio. File Demo.srt tersedia untuk penyuntingan dan NASKAH.md memuat urutan klik dan narasi. Jangan tampilkan takarir kedua di atas teks yang sudah melekat.

Kami memilih durasi tiga menit untuk latihan demo babak final. Ketentuan pengumpulan pada halaman 11 meminta tautan video aktif. Durasi tiga menit di halaman 8 mengatur demo langsung.

## Menyelesaikan tautan

1. Tonton rekaman sampai selesai pada laptop dan ponsel. Jika ingin narasi suara tim, baca NASKAH.md dengan jeda per adegan. Masukkan video dan audio sendiri ke editor video. Mulai pada 00.00 dan periksa sinkronisasi setiap 10 detik. Ekspor MP4 dan periksa hasil sebelum unggah.
2. Unggah video yang disetujui tim ke Google Drive dengan akses siapa pun yang memiliki tautan sebagai pelihat atau YouTube dengan visibilitas tidak publik (unlisted). Pastikan kebijakan akun kampus mengizinkan penonton eksternal.
3. Setelah pemrosesan selesai, salin URL penampil, uji tanpa akun pada jaringan lain, lompat ke menit kedua lalu putar sampai selesai. Simpan tautan di video_url dalam submission.json. Jangan gunakan URL editor atau lokasi lokal.

## Alternatif perekaman Windows

Jika versi aplikasi berubah, buka salinan HTML yang sudah dibangun ulang atau URL publik. Gunakan OBS dengan tangkapan jendela aplikasi dan resolusi yang menjaga tulisan terbaca. Periksa mikrofon, sembunyikan notifikasi, tutup tab pribadi, lakukan uji 10 detik lalu ulangi urutan NASKAH.md. Mulai dari halaman baru agar filter kembali ke bawaan. Gunakan Clipchamp atau editor pilihan untuk memangkas jeda awal dan akhir.

## Reproduksi rekaman otomatis

Gunakan salinan proyek untuk menghindari tertimpanya hasil sebelumnya. Pasang dependensi opsional, Chromium Playwright serta FFmpeg dengan libass dan libx264. Dari akar jalankan `python scripts/record_demo.py`. Alternatifnya masukkan lokasi executable Chromium sebagai argumen pertama. Skrip menjalankan aplikasi lokal dengan jaringan browser dimatikan, menjalankan interaksi nyata, menangkap bingkai layar saat berubah dan menggabungkannya menjadi MP4. Tinjau hasil karena kecepatan mesin dapat memengaruhi transisi.
