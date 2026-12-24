# Seri Arsitektur Nusantara (terjadwal)

Folder ini tidak ikut tayang di octonaut.id (folder berawalan garis bawah diabaikan Jekyll/GitHub Pages).

- `content/<slug>.py`: isi 24 artikel.
- `publish.py`: jadwal terbit (`SCHEDULE`) dan generator halaman. Menulis artikel yang tanggalnya sudah tiba ke `belajar/<slug>/`, lalu memperbarui `belajar/index.html`, `sitemap.xml`, `llms.txt`, dan unit di `academy/arsitek/`.
- Workflow `.github/workflows/terbit-arsitektur-nusantara.yml` menjalankan `publish.py` setiap jam (cek artikel yang tanggalnya sudah tiba).

Mengubah tanggal: edit `SCHEDULE` di `publish.py`. Menunda semua: nonaktifkan workflow di tab Actions.
Menjalankan lokal: `python3 _terjadwal/nusantara/publish.py --today 2027-01-04`.
