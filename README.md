# Ayo Gerak! bersama Gembul

Game gerak 3D untuk anak usia 3–6 tahun. Anak bermain di depan kamera HP, lalu Gembul ikut bergerak.

Satu sesi: tirukan hewan (berganti tiap hari), Dengar dan Lakukan, Lompat Angka, Jadi Patung, misi tanpa layar, lalu Gembul tidur. Ada juga mode Makan bareng Gembul tanpa kamera. Tingkat 3–4 dan 5–6 tahun dipilih di menu Orang tua.

## Menjalankan
Situs statis tanpa proses build. Kamera hanya jalan lewat `https` atau `localhost`.

    python3 -m http.server 8000

## Isi
- `index.html`: seluruh kode game
- `suara/`: 4 pilihan suara pemandu. Potongan waktunya ada di `VOICE` dalam `index.html`, jadi keduanya harus diganti bersamaan.
- `pose/`: pembaca gerak MediaPipe Pose (Apache 2.0)
- `three/`: three.js 0.180.0 (MIT)

## Privasi dan suara
Gambar kamera diproses di perangkat, tidak direkam dan tidak dikirim. Suara dibuat dengan AI (Supertonic 3, OpenRAIL-M); keterangan ini perlu tetap tampil di menu Orang tua.
