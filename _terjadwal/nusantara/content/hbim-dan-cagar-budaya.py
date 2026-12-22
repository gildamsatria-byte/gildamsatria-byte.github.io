ARTICLE = dict(
    slug="hbim-dan-cagar-budaya",
    unit="019",
    title="HBIM: Heritage BIM untuk Dokumentasi Cagar Budaya",
    desc="Apa itu HBIM atau heritage BIM: alur laser scan, fotogrametri, point cloud, pemodelan, data kondisi, kaitan UU Cagar Budaya, IFC, digital twin, dan rumah adat.",
    h1="HBIM untuk cagar budaya: dari point cloud ke model yang menyimpan kondisi dan sejarah bangunan",
    tag="ARSITEKTUR NUSANTARA · BIM DAN PELESTARIAN",
    lede="Bangunan lama jarang punya gambar yang lengkap. HBIM (Historic atau Heritage Building Information Modelling) membalik urutan BIM biasa: bangunannya sudah ada, lalu diukur dan dimodelkan. Artikel ini menjelaskan alur kerjanya, kaitannya dengan UU Cagar Budaya, dan pelajarannya untuk rumah adat.",
    facts=[
        ("50 tahun", "usia minimal kriteria cagar budaya dalam Pasal 5 UU 11/2010"),
        ("Pasal 53", "pelestarian harus didukung pendokumentasian sebelum ada perubahan"),
        ("1,6 cm", "RMSE dimensi model HBIM Gereja Boro dalam skripsi UGM 2025"),
    ],
    body="""
<div class="note"><strong>Ringkasnya:</strong> HBIM adalah model BIM dari bangunan bersejarah yang dibuat dari hasil ukur, biasanya laser scan dan fotogrametri. Nilainya bukan di gambar 3D yang cantik, tetapi di informasi yang menempel pada tiap elemen: bahan, kondisi, riwayat perbaikan, dan sumber datanya. UU Cagar Budaya meminta pendokumentasian sebelum ada pekerjaan yang bisa mengubah keaslian, dan HBIM adalah salah satu cara rapi untuk memenuhinya.</div>

<p>Pada proyek baru, model BIM dibuat sebelum bangunan berdiri. Pada bangunan bersejarah, bangunannya sudah ada, tetapi gambarnya sering hilang atau tidak sesuai kondisi. Di sini BIM dipakai untuk merekam, bukan merancang. Kalau Anda belum mengenal BIM dan formatnya, baca dulu <a href="/belajar/format-ifc/">format IFC</a>.</p>

<h2>Apa itu HBIM</h2>
<p>Salah satu rujukan awal HBIM adalah makalah Maurice Murphy, Eugene McGovern, dan Sara Pavia di ISPRS Archives (2011). Di situ HBIM digambarkan sebagai sistem dengan dua bagian. Bagian pertama adalah pustaka objek parametrik yang disusun dari sumber sejarah, seperti traktat klasik dan buku pola bangunan. Bagian kedua adalah cara memetakan objek itu ke data point cloud dari laser scan dan survei foto.</p>
<p>Mereka menyebutnya proses rekayasa balik. Objek parametrik ditempatkan di atas hasil scan sebagai komponen bangunan, sampai seluruh bangunan terbentuk. Dari model itu bisa keluar potongan, detail, daftar elemen, proyeksi ortografis, dan model 3D bertekstur. Pada makalah itu, objek dibuat dengan GDL di ArchiCAD.</p>
<p>Bagi arsitek Indonesia, pustaka objek ini penting. Tiang, umpak, balok tumpang sari, atau kuda-kuda rumah adat punya pola yang berulang. Kalau polanya dipahami, satu objek parametrik bisa dipakai untuk banyak bangunan sejenis.</p>

<h2>Alur kerja HBIM</h2>
<p>Dua skripsi Teknik Geodesi UGM memberi gambaran alur yang dipakai di Indonesia. Keduanya memakai pemindai laser genggam SLAM, titik kontrol GNSS RTK, dan pemodelan di Autodesk Revit.</p>

<div class="tw"><table>
<thead><tr><th>Tahap</th><th>Contoh alat dan cara</th><th>Keluaran</th></tr></thead>
<tbody>
<tr><td>1. Titik kontrol</td><td>GNSS RTK untuk mengikat data ke koordinat</td><td>Kerangka acuan ukur</td></tr>
<tr><td>2. Pengukuran</td><td>Laser scanner genggam SLAM, laser scanner terestrial, foto drone</td><td>Data scan dan foto mentah</td></tr>
<tr><td>3. Pengolahan</td><td>Registrasi scan, penyaringan noise, SfM-MVS untuk foto</td><td>Point cloud gabungan berwarna</td></tr>
<tr><td>4. Pemodelan</td><td>Dinding, lantai, kolom, atap, objek khusus di aplikasi BIM</td><td>Model elemen dengan atribut</td></tr>
<tr><td>5. Validasi</td><td>Ukur ulang dimensi dengan total station atau meteran</td><td>Nilai ketelitian, misalnya RMSE</td></tr>
<tr><td>6. Informasi</td><td>Bahan, kondisi, sejarah, sumber data per elemen</td><td>Model yang bisa ditanya dan diperbarui</td></tr>
</tbody>
</table></div>

<p>Pada skripsi tentang Gereja Santa Theresia Lisieux Boro (2025), data SLAM untuk interior dan eksterior digabung dengan foto drone untuk atap. Luas area yang dimodelkan sekitar 1.929,3 m². Point cloud SLAM mencapai RMSE total 5,8 cm, dan model padatnya 1,6 cm. Model kemudian ditampilkan di platform web yang bisa menampilkan properti elemen dan potongan.</p>
<p>Pada skripsi tentang Gedung Pusat UGM (2026), model dibuat sampai LOD 3 dengan RMSE 0,017 m. Namun uji t berpasangan menunjukkan dimensi model masih berbeda nyata dari ukuran lapangan. Ini pengingat penting: ketelitian harus diuji dan dilaporkan, bukan diasumsikan.</p>
<p>Fotogrametri juga bisa memakai video. Departemen Teknik Geodesi UGM memberitakan penelitian pemodelan 3D candi berbasis videogrametri untuk mendukung H-BIM. Metode SfM-MVS dinilai lebih unggul dalam akurasi geometri, sedangkan NeRF lebih cocok untuk objek kecil dengan detail visual tinggi.</p>

<h2>Kaitan dengan UU Cagar Budaya</h2>
<p>Undang-Undang Nomor 11 Tahun 2010 tentang Cagar Budaya disahkan pada 24 November 2010. Pasal 5 memuat kriteria untuk benda, bangunan, atau struktur cagar budaya. Dua di antaranya: berusia 50 tahun atau lebih, dan mewakili masa gaya paling singkat 50 tahun.</p>
<p>Pasal yang paling dekat dengan HBIM adalah Pasal 53 ayat (4): pelestarian harus didukung kegiatan pendokumentasian sebelum dilakukan kegiatan yang dapat mengubah keasliannya. Penjelasan undang-undang menyebut pendokumentasian sebagai pendataan, antara lain uraian teks, grafis, dan audio. Model HBIM bisa menyatukan ketiganya pada elemen yang bersangkutan.</p>
<p>Pasal 77 ayat (1) mengatur pemugaran lewat rekonstruksi, konsolidasi, rehabilitasi, dan restorasi. Penjelasannya menekankan keaslian bahan, teknik pengerjaan, dan tata letak. Ketiga hal itu bisa dicatat sebagai atribut model, sehingga keputusan pemugaran punya dasar data yang bisa ditelusuri. Undang-undang ini juga mengenal Register Nasional, daftar resmi cagar budaya. Model yang rapi memudahkan data untuk pendaftaran.</p>

<h2>Dari HBIM ke IFC dan digital twin</h2>
<p>Model HBIM sebaiknya tidak terkunci di satu aplikasi. IFC adalah format terbuka yang menyimpan jenis elemen, letaknya di lantai mana, dan properti tambahan yang disebut Pset. Bahan, kondisi, atau tahun perbaikan bisa disimpan sebagai Pset. Penjelasannya ada di <a href="/belajar/format-ifc/">artikel format IFC</a>.</p>
<p>Setelah dokumentasi selesai, bangunan tetap dipakai dan berubah. Di sinilah konsep <a href="/belajar/digital-twin-gedung/">digital twin gedung</a> masuk: model yang terus diperbarui dengan data kondisi nyata, misalnya catatan inspeksi retak atau rembes lengkap dengan tanggalnya.</p>
<p>Di ekosistem Octonaut, <a href="https://kembar.octonaut.id/" target="_blank" rel="noopener">Kembar</a> membuka model IFC sebagai kembaran digital. Menurut halaman produk Octonaut, Kembar menampilkan model 3D IFC dengan struktur lantai dan properti (Pset). Fitur lainnya adalah penempatan dan pemantauan sensor IoT, dasbor dan riwayat inspeksi, serta anggota tim dan data aset (AIM). Untuk bangunan cagar budaya, pemantauan sensor dan riwayat inspeksi adalah dua fitur yang paling relevan. LiteBIM juga bisa mengimpor IFC dari Revit, ArchiCAD, dan aplikasi BIM lain.</p>

<h2>Pelajaran untuk mendokumentasikan rumah adat</h2>
<p>Banyak rumah adat bukan cagar budaya resmi, tetapi pengetahuan membangunnya sama rentannya. Dezeen mencatat bahwa pada pelestarian Mbaru Niang di Wae Rebo (dirancang 2008, selesai 2011), keterampilan membangun yang dulu diwariskan antargenerasi sudah mulai hilang dari ingatan. Mahasiswa ikut membangun dan mendokumentasikan prosesnya. Kisahnya ada di {{L:mbaru-niang-wae-rebo|artikel Mbaru Niang Wae Rebo}}.</p>
<ul>
<li><strong>Rekam proses, bukan hanya hasil.</strong> Urutan memasang tiang, ikatan, dan atap sama pentingnya dengan bentuk akhir.</li>
<li><strong>Simpan istilah lokal.</strong> Beri nama elemen dengan istilah setempat dan padanannya. Ini menjaga bahasa {{L:arsitektur-nusantara|arsitektur nusantara}} tetap hidup di data.</li>
<li><strong>Catat sumber tiap data.</strong> Tandai mana yang diukur, mana yang dari wawancara, dan mana yang diperkirakan.</li>
<li><strong>Libatkan pemilik dan tukang.</strong> Mereka yang paling tahu bagian mana yang pernah diganti.</li>
</ul>

<h2>Pelajaran untuk merancang hari ini</h2>
<ul>
<li><strong>Ukur sebelum mengubah.</strong> Renovasi bangunan lama sebaiknya dimulai dari model kondisi eksisting, bukan dari gambar lama yang belum diverifikasi.</li>
<li><strong>Laporkan ketelitian.</strong> Tulis metode ukur dan RMSE di lembar model, seperti yang dilakukan penelitian UGM.</li>
<li><strong>Pisahkan geometri dan informasi.</strong> Geometri boleh disederhanakan, asal informasi bahan dan kondisinya lengkap dan jujur.</li>
<li><strong>Pakai format terbuka.</strong> Simpan salinan IFC agar data tetap terbaca saat aplikasinya berganti.</li>
<li><strong>Rencanakan pembaruan.</strong> Model yang tidak diperbarui setelah inspeksi akan menyimpang dari kondisi bangunan.</li>
</ul>
""",
    quiz=[
        ("Apa dua bagian sistem HBIM menurut Murphy, McGovern, dan Pavia?", "Pustaka objek parametrik yang disusun dari sumber sejarah, dan cara memetakan objek itu ke point cloud dari laser scan dan survei foto."),
        ("Pasal mana dalam UU 11/2010 yang mewajibkan pendokumentasian sebelum perubahan, dan apa isinya?", "Pasal 53 ayat (4): pelestarian harus didukung kegiatan pendokumentasian sebelum dilakukan kegiatan yang dapat mengubah keasliannya."),
        ("Mengapa ketelitian model HBIM perlu diuji?", "Karena model bisa tampak rapi tetapi dimensinya berbeda dari lapangan, seperti temuan uji t pada skripsi Gedung Pusat UGM."),
    ],
    faq=[
        ("Apa itu HBIM?", "HBIM (Historic atau Heritage Building Information Modelling) adalah model BIM bangunan bersejarah yang dibuat dari hasil ukur seperti laser scan dan fotogrametri. Tiap elemen menyimpan informasi bahan, kondisi, dan sejarahnya."),
        ("Apa bedanya HBIM dan BIM biasa?", "BIM biasa dibuat sebelum bangunan berdiri untuk merancang dan membangun. HBIM dibuat dari bangunan yang sudah ada untuk merekam, menganalisis, dan merencanakan pelestarian."),
        ("Alat apa yang dipakai untuk membuat HBIM?", "Biasanya laser scanner terestrial atau genggam SLAM, foto drone untuk fotogrametri, GNSS untuk titik kontrol, lalu aplikasi BIM untuk pemodelan."),
        ("Apakah HBIM diwajibkan UU Cagar Budaya?", "UU 11/2010 tidak menyebut HBIM. Undang-undang itu mewajibkan pendokumentasian sebelum kegiatan yang dapat mengubah keaslian, dan HBIM adalah salah satu cara melakukannya."),
        ("Apa hubungan HBIM dengan digital twin?", "HBIM merekam kondisi bangunan pada satu waktu. Digital twin melanjutkannya dengan data inspeksi dan sensor yang terus diperbarui selama bangunan dipakai."),
    ],
    sources=[
        ("https://isprs-archives.copernicus.org/articles/XXXVIII-5-W16/1/2011/", "Historic Building Information Modelling: Adding Intelligence to Laser and Image Based Surveys", "ISPRS Archives (Murphy, McGovern, Pavia, 2011)", "Definisi HBIM, pustaka objek parametrik, pemetaan ke point cloud, GDL di ArchiCAD, keluaran potongan dan detail."),
        ("https://jdih.surabaya.go.id/uploads/peraturan/3614_uu_11-2010.pdf", "Undang-Undang Nomor 11 Tahun 2010 tentang Cagar Budaya", "JDIH Kota Surabaya (salinan UU)", "Tanggal pengesahan, definisi, kriteria Pasal 5, Pasal 53 ayat (4), Pasal 77 ayat (1), Register Nasional."),
        ("https://www.peraturan.go.id/files/uu11-2010pjl.pdf", "Penjelasan Undang-Undang Nomor 11 Tahun 2010", "peraturan.go.id", "Arti kegiatan pendokumentasian dan prinsip keaslian bahan, teknik pengerjaan, dan tata letak."),
        ("https://etd.repository.ugm.ac.id/penelitian/detail/265240", "Pembuatan HBIM Bangunan Gereja Santa Theresia Lisieux Boro menggunakan SLAM-LiDAR", "Repositori UGM (Wardhana, 2025)", "Alur SLAM-LiDAR dan drone, GNSS RTK, Revit, luas 1.929,3 m², RMSE 5,8 cm dan 1,6 cm, tampilan web."),
        ("https://etd.repository.ugm.ac.id/penelitian/detail/288004", "Pemodelan HBIM Gedung Pusat UGM dengan Handheld Laser Scanner SLAM 3D", "Repositori UGM (Rizky, 2026)", "LOD 3, RMSE 0,017 m, hasil uji t berpasangan, validasi dengan total station."),
        ("https://geodesi.ugm.ac.id/peneliti-ugm-kembangkan-model-3d-candi-berbasis-ai-untuk-dukung-heritage-bim/", "Peneliti UGM Kembangkan Model 3D Candi Berbasis AI untuk Dukung Heritage BIM", "Departemen Teknik Geodesi UGM", "Videogrametri, perbandingan SfM-MVS dan NeRF untuk H-BIM."),
        ("https://www.dezeen.com/2013/05/08/preservation-of-the-mbaru-niang-by-rumah-asuh/amp/", "Preservation of the Mbaru Niang by Rumah Asuh", "Dezeen", "Tahun rancang dan selesai, keterampilan membangun yang memudar, peran mahasiswa dalam dokumentasi."),
    ],
)
