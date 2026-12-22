ARTICLE = dict(
    slug="atap-dan-tritisan-rumah-tropis",
    title="Desain Rumah Tropis: Atap, Tritisan, dan Cara Mengukurnya",
    desc="Desain rumah tropis dimulai dari atap: kemiringan untuk hujan, tritisan yang membayangi dinding, ruang bawah atap, OTTV SNI 6389:2020, dan rumus tritisan.",
    h1="Desain rumah tropis dimulai dari atap: tritisan, kemiringan, dan cara mengira panjang overstek",
    tag="ARSITEKTUR NUSANTARA · PRINSIP DESAIN TROPIS",
    lede="Rumah di Nusantara dirancang dari atap, bukan dari dinding. Atap yang besar dan tritisan yang lebar memayungi dinding dan jendela dari matahari dan hujan. Artikel ini menjelaskan alasannya, kaitannya dengan OTTV, dan cara menghitung panjang tritisan dengan geometri sederhana.",
    facts=[
        ("35 W/m²", "batas OTTV dinding luar menurut SNI 6389:2020"),
        ("10 W/m²", "batas RTTV atap yang tidak punya bidang kaca, menurut SNI 6389:2020"),
        ("2008", "tahun Prijotomo menyampaikan orasi Arsitektur Nusantara: Arsitektur Perteduhan di ITS"),
    ],
    body="""
<div class="note"><strong>Ringkasnya:</strong> di iklim tropis lembap, atap adalah peneduh utama. Kemiringannya membuang hujan, tritisannya membayangi dinding dan jendela, dan ruang di bawahnya menyangga panas sebelum masuk ke kamar. Panjang tritisan bisa dikira dari sudut matahari dengan rumus P = D / tan θ, lalu diperiksa dengan analisis matahari.</div>

<p>Kalau rumah tropis disederhanakan menjadi satu elemen, elemen itu adalah atap. Pada 19 April 2008, Josef Prijotomo menyampaikan orasi guru besar di ITS berjudul <em>Arsitektur Nusantara: Arsitektur Perteduhan dan Arsitektur Liyan</em>. Menurut laporan ITS, ia menyebut arsitektur Jawa lebih mengarah pada konsep berteduh daripada berlindung.</p>
<p>Prijotomo juga membandingkan urutan merancang. Arsitektur manca dimulai dari denah dan diakhiri dengan atap. Arsitektur Nusantara dimulai dengan mengamankan atap. Dinding tidak wajib, karena bangunan perteduhan ingin menyatu dengan lingkungannya.</p>

<h2>Atap sebagai peneduh, bukan penutup</h2>
<p>Gagoek Hardiman (2012) merangkum prinsip dasar arsitektur tradisional Nusantara: atap untuk perlindungan terhadap radiasi matahari dan air hujan. Dua beban iklim utama di Indonesia memang datang dari atas. Matahari tinggi hampir sepanjang tahun, dan hujan bisa turun deras dengan angin.</p>
<p>Karena itu, atap rumah adat sering tampak dominan dibanding dindingnya. Atap tidak hanya menutup ruang dalam. Ia juga membayangi teras, dinding, dan halaman di sekitarnya. Di bawah atap seperti ini, kegiatan bisa berlangsung di ruang setengah terbuka yang tetap teduh dan kering.</p>

<h2>Kemiringan atap untuk hujan deras</h2>
<p>Atap miring membuang air lebih cepat dan lebih jarang bocor dibanding atap datar. Kajian Junita dkk. (2025) tentang arsitektur tropis di Indonesia menyebut atap datar rawan bocor dan butuh drainase yang baik bila dipakai. Kajian yang sama menyebut curah hujan bisa lebih dari 3000 mm per tahun.</p>
<p>Berapa derajat? Dua tulisan yang kami buka menyarankan sekitar 30 derajat atau lebih (Nugroho dan Wahyuningrum, 2013; Junita dkk., 2025). Keduanya tidak menyertakan data pendukung. Batas yang mengikat di lapangan adalah kemiringan minimum produk penutup atap yang dipakai, sesuai petunjuk produsennya.</p>

<h2>Tritisan: payung untuk dinding dan jendela</h2>
<p>Tritisan atau overstek adalah bagian atap yang menjorok keluar dari dinding. Fungsinya dua. Pertama, membayangi dinding dan bukaan dari matahari langsung. Kedua, menahan hujan yang terbawa angin supaya tidak membasahi dinding dan masuk lewat jendela (Hardiman, 2012; Junita dkk., 2025).</p>
<p>Dinding yang tidak terkena matahari langsung lebih sedikit menyimpan panas. Jendela yang terbayangi meneruskan lebih sedikit panas matahari ke dalam ruang. Inilah yang dihitung dalam OTTV.</p>

<h3>Hubungannya dengan OTTV dan SNI 6389:2020</h3>
<p>SNI 6389:2020 tentang konservasi energi selubung bangunan pada bangunan gedung menetapkan nilai OTTV dinding luar tidak boleh melebihi 35 W/m². Untuk atap, batas RTTV juga 35 W/m², atau 10 W/m² bila atap tidak punya bidang kaca.</p>
<p>Peneduh luar masuk ke hitungan lewat koefisien peneduh. Koefisien peneduh sistem fenestrasi dihitung sebagai SC = SCk × SCeff, yaitu koefisien kaca dikali koefisien peneduh efektif. SNI ini membedakan peneduh horizontal (tritisan), sirip vertikal, dan kombinasi keduanya. Tirai dan krei di dalam ruang diabaikan dalam OTTV. Artinya, tritisan yang dirancang baik bisa menurunkan OTTV tanpa mengganti kaca.</p>
<p>Standar ini berlaku untuk bangunan gedung, tetapi logikanya berguna juga untuk rumah. Cara membaca hasil OTTV dari model dijelaskan di artikel <a href="/belajar/analisis-energi-model-ifc/">analisis energi model IFC</a>. Pemeriksaan di lapangan agar kaca dan atap sesuai hitungan dibahas di <a href="/belajar/pengawasan-selubung-bangunan/">pengawasan selubung bangunan</a>.</p>

<h2>Ruang di bawah atap sebagai penyangga panas</h2>
<p>Atap menerima panas matahari paling banyak. Ruang di antara penutup atap dan plafon menjadi lapisan udara yang menahan sebagian panas itu sebelum sampai ke kamar. Junita dkk. (2025) menyebut ruang di bawah atap miring membantu mengurangi panas, dan mengutip Shang dkk. (2020) bahwa rongga plafon dan lapisan reflektif menambah tahanan termal.</p>
<p>Warna juga berpengaruh. Permukaan atap berwarna terang menyerap radiasi matahari lebih sedikit daripada yang gelap. Pada rumah tradisional, ruang bawah atap sering dipakai juga, misalnya rakkeang rumah Bugis untuk menyimpan padi.</p>

<div class="tw"><table>
<thead><tr><th>Elemen atap</th><th>Fungsi</th><th>Ukuran rujukan atau aturan praktis</th></tr></thead>
<tbody>
<tr><td>Kemiringan bidang atap</td><td>Membuang hujan deras dengan cepat</td><td>Sekitar 30 derajat atau lebih disarankan Nugroho dan Wahyuningrum (2013) serta Junita dkk. (2025); batas minimum mengikuti produk penutup atap</td></tr>
<tr><td>Tritisan atau overstek</td><td>Membayangi dinding dan jendela, menahan tempias</td><td>Tidak ada angka seragam di sumber yang dibuka; kira dengan P = D / tan θ</td></tr>
<tr><td>Peneduh pada jendela</td><td>Mengurangi panas matahari lewat kaca</td><td>Masuk OTTV sebagai SC = SCk × SCeff (SNI 6389:2020)</td></tr>
<tr><td>Atap secara keseluruhan</td><td>Membatasi panas yang masuk lewat atap</td><td>RTTV maksimum 35 W/m², atau 10 W/m² tanpa bidang kaca (SNI 6389:2020)</td></tr>
<tr><td>Rongga atap dan plafon</td><td>Menyangga panas sebelum masuk ruang</td><td>Rongga dan lapisan reflektif menambah tahanan termal (Junita dkk., mengutip Shang dkk.)</td></tr>
<tr><td>Warna penutup atap</td><td>Mengurangi panas yang diserap</td><td>Warna terang menyerap lebih sedikit radiasi (Junita dkk., 2025)</td></tr>
</tbody></table></div>

<h2>Mengira panjang tritisan dari sudut matahari</h2>
<p>Bayangkan potongan tegak lurus dinding. Tepi tritisan menjorok sejauh P dari dinding. D adalah jarak tegak dari tepi tritisan ke titik terbawah yang ingin dibayangi, misalnya ambang bawah jendela. θ adalah sudut bayangan vertikal, yaitu sudut sinar matahari terhadap bidang datar bila dilihat pada potongan itu.</p>
<p>Bayangan tepi tritisan jatuh sejauh P × tan θ di bawahnya. Supaya titik terbawah ikut terbayangi, P × tan θ harus sama dengan atau lebih besar dari D. Jadi:</p>
<p><strong>P = D / tan θ</strong></p>
<p>Sudut bayangan vertikal tidak sama dengan tinggi matahari, kecuali matahari tepat di depan dinding. Hubungannya: tan θ = tan(tinggi matahari) / cos(selisih azimut matahari dan arah hadap dinding). Ambil tinggi dan azimut matahari dari diagram lintasan matahari lokasi Anda.</p>
<p><strong>Contoh dengan asumsi.</strong> Angka berikut hanya asumsi untuk latihan, bukan data lokasi tertentu. Tepi tritisan 1,9 m di atas ambang bawah jendela, jadi D = 1,9 m.</p>
<ul>
<li>Bila θ = 70°, tan θ ≈ 2,75, maka P ≈ 1,9 / 2,75 ≈ 0,69 m.</li>
<li>Bila θ = 60°, tan θ ≈ 1,73, maka P ≈ 1,10 m.</li>
<li>Bila θ = 45°, tan θ = 1, maka P = 1,9 m.</li>
</ul>
<p>Polanya jelas. Saat matahari rendah, tritisan yang dibutuhkan cepat memanjang. Pada dinding yang menerima matahari rendah pagi atau sore, tritisan saja sering tidak cukup. Di sana, sirip vertikal, kisi, atau pohon lebih masuk akal, dan SNI 6389:2020 juga menghitung sirip vertikal serta kombinasinya.</p>

<h2>Memeriksa bayangan di LiteBIM</h2>
<p>Rumus di atas memberi perkiraan awal. Untuk memeriksanya, modelkan rumah di <a href="https://litebim.octonaut.id/" target="_blank" rel="noopener">LiteBIM</a>. Menurut keterangan produknya, LiteBIM punya render 3D dengan bayangan matahari sesuai lokasi dan jam. Ada juga analisis indikatif energi (OTTV), lintasan matahari, dan pencahayaan dengan laporan PDF.</p>
<p>Atap bisa dibuat dengan alat Atap untuk denah persegi atau Atap (polyline) untuk denah tidak persegi. Ada juga atap otomatis perisai atau pelana yang mengikuti bentuk denah, termasuk denah L dan T. Urutan kerjanya ada di panduan <a href="/belajar/mulai-litebim/">mulai LiteBIM</a>.</p>

<h2>Pelajaran untuk merancang rumah hari ini</h2>
<ol>
<li><strong>Mulai dari atap.</strong> Tentukan bidang atap, tritisan, dan teras sebelum mengunci letak jendela. Jendela yang tidak terlindungi atap akan menjadi sumber panas dan tempias.</li>
<li><strong>Hitung tritisan per sisi.</strong> Sisi yang berbeda menerima sudut matahari berbeda. Pakai P = D / tan θ untuk tiap sisi, lalu cek dengan bayangan di model.</li>
<li><strong>Jangan andalkan tritisan untuk matahari rendah.</strong> Tambahkan sirip, kisi, atau vegetasi pada sisi yang terkena matahari pagi atau sore.</li>
<li><strong>Beri ruang bawah atap.</strong> Rongga atap dengan lapisan reflektif dan plafon membantu menahan panas. Atap terang lebih baik daripada atap gelap untuk panas.</li>
<li><strong>Cek aturan dan produk.</strong> Kemiringan mengikuti penutup atap yang dipilih. Untuk bangunan gedung, pastikan OTTV dan RTTV memenuhi SNI 6389:2020.</li>
</ol>
<p>Hubungan atap dengan aliran udara dibahas di {{L:ventilasi-silang|ventilasi silang}}, dan penerapannya pada rumah kecil di {{L:rumah-tropis-tipe-36|rumah tropis tipe 36}}.</p>
""",
    quiz=[
        ("Apa maksud Prijotomo dengan arsitektur perteduhan?", "Arsitektur Nusantara dimulai dengan mengamankan atap untuk berteduh, bukan dengan dinding untuk berlindung. Dinding tidak wajib karena bangunan ingin menyatu dengan lingkungannya."),
        ("Tepi tritisan 1,5 m di atas ambang jendela dan sudut bayangan vertikal diasumsikan 60 derajat. Berapa panjang tritisan minimum?", "P = D / tan θ = 1,5 / 1,73 ≈ 0,87 m."),
        ("Bagaimana tritisan masuk ke hitungan OTTV menurut SNI 6389:2020?", "Lewat koefisien peneduh sistem fenestrasi, SC = SCk × SCeff, dengan SCeff sebagai koefisien peneduh efektif dari peneduh luar seperti tritisan dan sirip."),
    ],
    faq=[
        ("Berapa lebar tritisan rumah tropis yang ideal?", "Tidak ada satu angka. Lebar tritisan bergantung pada tinggi tepinya dari jendela dan sudut matahari di sisi itu. Pakai rumus P = D / tan θ lalu cek bayangannya di model 3D."),
        ("Berapa kemiringan atap rumah tropis?", "Beberapa tulisan menyarankan sekitar 30 derajat atau lebih untuk membuang hujan deras. Batas yang mengikat adalah kemiringan minimum dari produsen penutup atap yang dipakai."),
        ("Apa itu OTTV dan berapa batasnya?", "OTTV adalah nilai perpindahan panas menyeluruh lewat dinding luar. SNI 6389:2020 menetapkan batas 35 W/m², dan untuk atap RTTV juga 35 W/m² atau 10 W/m² bila atap tanpa bidang kaca."),
        ("Apakah tritisan bisa menurunkan OTTV?", "Bisa. SNI 6389:2020 memasukkan peneduh luar seperti tritisan dan sirip ke hitungan lewat koefisien peneduh efektif, sehingga jendela yang terbayangi meneruskan lebih sedikit panas matahari."),
        ("Kenapa atap datar kurang cocok untuk rumah tropis?", "Atap datar rawan bocor saat hujan deras dan butuh drainase yang baik. Atap datar juga tidak memberi tritisan dan rongga udara di bawah atap seperti atap miring."),
    ],
    sources=[
        ("https://www.its.ac.id/news/gubes-ke-65-angkat-arsitektur-nusantara-sebagai-liyan/", "Gubes ke-65 Angkat Arsitektur Nusantara sebagai Liyan", "ITS", "Orasi Prijotomo 19 April 2008, konsep berteduh vs berlindung, desain dimulai dari atap, dinding tidak wajib"),
        ("https://jurnal.ubl.ac.id/index.php/ja/article/download/307/309", "Pertimbangan Iklim Tropis Lembab dalam Konsep Arsitektur Bangunan Modern", "Gagoek Hardiman, JA! Universitas Bandar Lampung (2012)", "Atap untuk perlindungan terhadap radiasi matahari dan hujan; tritisan melindungi bukaan"),
        ("https://journal.um-surabaya.ac.id/architeria/article/download/16687/11395/93117", "Perkembangan Arsitektur Tropis di Indonesia", "Junita, Chafifah, Brilliana, ARCHIteria Vol. 4 No. 2 (2025)", "Kemiringan di atas 30 derajat, atap datar rawan bocor, tritisan lebar, ruang bawah atap, rongga plafon dan lapisan reflektif, warna terang, curah hujan lebih dari 3000 mm per tahun"),
        ("https://ejournal.undip.ac.id/index.php/modul/article/download/4750/4300", "Kesesuaian Rumah Minimalis Terhadap Iklim Tropis", "Nugroho dan Wahyuningrum, MODUL Vol. 13 No. 1 (2013)", "Saran kemiringan atap sekitar 30 derajat; tritisan melindungi dinding dari matahari"),
        ("https://greenbuilding.ft.ugm.ac.id/wp-content/uploads/sites/978/2025/03/SNI-6389_2020-OTTV.pdf", "SNI 6389:2020 Konservasi energi selubung bangunan pada bangunan gedung", "BSN (salinan di situs Green Building FT UGM)", "Batas OTTV 35 W/m², RTTV 35 dan 10 W/m², SC = SCk × SCeff, peneduh horizontal, sirip vertikal, kombinasi, tirai dalam diabaikan"),
        ("https://jurnalpermukiman.pu.go.id/index.php/JP/article/download/255/pdf/1176", "Makna Ruang Sakral pada Tata Ruang Dalam Rumah Panggung Tradisional Bugis", "Naing, Hadi, Djamereng, Jurnal Permukiman 14(2) (2019)", "Rakkeang rumah Bugis dipakai menyimpan padi"),
    ],
    unit="009",
)
