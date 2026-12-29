# Ayo Gerak! bersama Tumpi

Game gerak 3D untuk anak usia 3–6 tahun. Anak bermain di depan kamera HP, lalu Tumpi ikut bergerak.

Satu sesi berisi lima misi yang berganti tiap hari: tirukan hewan, Dengar dan Lakukan atau Jadi Patung, Lompat Angka atau Pilih Kiri-Kanan, Tangkap Huruf, lalu misi tanpa layar. Ada juga Makan bareng dan Sikat gigi tanpa kamera. Usia, nama anak, dan suara diatur di menu Orang tua.

Bintang dari Petualangan yang dimainkan dengan kamera disimpan di HP (kunci `ag-toko`) dan bisa ditukar aksesoris Tumpi di Toko Tumpi, dengan harga tetap. Kegiatan Keseharian yang selesai sampai akhir menambah 3 bintang. Di Mode bebas, Nyetir mobil tampil 3D dari mata Tumpi (mobil jalan saat anak menjulurkan dua tangan seperti pegang setir), dan Lari Tumpi dari belakang Tumpi.

## Menjalankan
Situs statis tanpa proses build. Kamera hanya jalan lewat `https` atau `localhost`.

    python3 -m http.server 8000

## Isi
- `index.html`: seluruh kode game
- `suara/`: 2 pilihan suara pemandu, dibagi per kelompok misi. Potongan waktunya ada di `VOICE` dalam `index.html`, jadi keduanya harus diganti bersamaan.
- `suara/nama/`: rekaman panggilan nama dan `daftar.json`
- `alat/`: `nama.txt` dan `nama.py` (nama baru), `kalimat.json` dan `kalimat.py` (kalimat baru)
- `pose/`: pembaca gerak MediaPipe Pose (Apache 2.0)
- `three/`: three.js 0.180.0 (MIT)

## Privasi dan suara
Gambar kamera diproses di perangkat, tidak direkam dan tidak dikirim. Suara dibuat dengan AI (Supertonic 3, OpenRAIL-M); keterangan ini perlu tetap tampil di menu Orang tua.
