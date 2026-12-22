ARTICLE = dict(
    slug="model-rumah-joglo-di-litebim",
    unit="012",
    title="Model Rumah Joglo 3D di LiteBIM: Langkah demi Langkah",
    desc="Tutorial model rumah joglo 3D di LiteBIM: soko guru, kolom, dinding dalem, lantai, pendekatan atap, tampak, potongan, sampai RAB, dengan batasan jujur.",
    h1="Model rumah joglo 3D di LiteBIM: dari soko guru sampai RAB, dan di mana model harus menyederhanakan",
    tag="ARSITEKTUR NUSANTARA · TUTORIAL LITEBIM",
    lede="Memodelkan joglo adalah latihan yang bagus untuk belajar BIM, karena rumah ini disusun dari modul kolom yang jelas. Tutorial ini memakai alat yang tertulis di panduan LiteBIM. Di bagian atap, kita jujur: atap joglo yang bertingkat hanya bisa didekati.",
    facts=[
        ("4", "soko guru di tengah memikul atap paling curam"),
        ("3", "susun atap joglo: brunjung, pananggap, emperan"),
        ("5,5 m", "tinggi soko guru pada satu joglo yang diteliti Subiyantoro"),
    ],
    body="""
<div class="note"><strong>Ringkasnya:</strong> Susun dulu modul kolom (soko guru di tengah, lalu baris tiang di luarnya), baru dinding, lantai, dan atap. LiteBIM punya atap otomatis perisai dan pelana. Atap joglo yang patah bertingkat dan sangat curam di tengah tidak bisa dibuat persis, jadi kita membuat pendekatan dan mencatat bedanya.</div>

<p>Joglo dinamai dari bentuk atapnya. Wikipedia menjelaskan bahwa empat tiang terdalam adalah yang paling tinggi, dan tiang-tiang di luarnya makin rendah. Di atas empat tiang itu ada <em>tumpang sari</em>, susunan balok bertingkat yang memikul kasau dan membentuk langit-langit seperti piramida terbalik. Sejarah dan tata ruangnya dibahas di {{L:rumah-joglo|artikel rumah joglo}}. Di sini kita fokus pada cara memodelkannya.</p>

<p>Buka aplikasinya di <a href="https://litebim.octonaut.id/" target="_blank" rel="noopener">litebim.octonaut.id</a> dan masuk dengan akun Gmail. Kalau ini pertama kali, baca dulu <a href="/belajar/mulai-litebim/">urutan kerja LiteBIM</a> untuk mengenal navigasi, Snap, dan Ortho.</p>

<h2>1. Pahami modul joglo sebelum menggambar</h2>
<p>Slamet Subiyantoro (2011) meneliti satu rumah joglo dan menyebut tiga jenis tiang: <em>saka guru</em>, <em>saka pananggap</em>, dan <em>saka emper</em>. Pada joglo yang ia teliti, saka guru setinggi 5,5 m dengan penampang 25 × 25 cm. Saka pananggap setinggi 4 m dengan penampang 20 × 20 cm. Atapnya juga tiga susun: <em>brunjung</em> di puncak, <em>pananggap</em> di tengah, dan <em>emperan</em> di luar.</p>
<p>Wikipedia untuk <em>saka guru</em> menyebut ukuran tiang umumnya antara 12 × 12 cm sampai 40 × 40 cm. Tiap tiang berdiri di atas umpak batu. Jadi tidak ada satu ukuran baku. Ukuran di bawah ini adalah <strong>contoh Octonaut untuk latihan</strong>, bukan ukuran adat.</p>

<div class="tw"><table>
<thead><tr><th>Bagian</th><th>Contoh ukuran latihan</th><th>Dasar</th></tr></thead>
<tbody>
<tr><td>Jarak antar soko guru</td><td>4 × 4 m</td><td>Asumsi Octonaut</td></tr>
<tr><td>Baris soko pananggap</td><td>2,5 m di luar soko guru, denah 9 × 9 m</td><td>Asumsi Octonaut</td></tr>
<tr><td>Baris soko emper</td><td>1,5 m di luar pananggap, denah 12 × 12 m</td><td>Asumsi Octonaut</td></tr>
<tr><td>Soko guru</td><td>25 × 25 cm, tinggi 5,5 m</td><td>Satu joglo yang diteliti Subiyantoro</td></tr>
<tr><td>Soko pananggap</td><td>20 × 20 cm, tinggi 4 m</td><td>Satu joglo yang diteliti Subiyantoro</td></tr>
<tr><td>Soko emper</td><td>Lebih rendah dari pananggap, misalnya 2,8 m</td><td>Asumsi Octonaut</td></tr>
</tbody>
</table></div>

<h2>2. Atur Snap dan tempatkan kolom</h2>
<p>Panduan LiteBIM tidak menyebut alat as grid khusus. Karena itu, kolom kita pakai sebagai titik acuan modul.</p>
<ol>
<li>Buka menu <strong>Snap</strong>, nyalakan <strong>Snap ke objek</strong> (Ujung, Tengah, Perpotongan), dan pilih ukuran grid, misalnya 5 cm.</li>
<li>Nyalakan <strong>Ortho</strong>, atau tahan Shift atau F8, supaya garis tetap tegak lurus.</li>
<li>Dari menu <strong>Struktur</strong>, pilih <strong>Kolom</strong>. Tempatkan empat soko guru di sudut kotak 4 × 4 m.</li>
<li>Pilih satu soko guru, lalu klik <strong>Simpan tipe dari elemen terpilih</strong>. Ulangi untuk soko pananggap dan soko emper, supaya ukurannya bisa dipakai ulang.</li>
<li>Tempatkan baris pananggap dan baris emper. Periksa jaraknya dengan <strong>Dimensi</strong> dari menu <strong>Anotasi</strong>.</li>
</ol>
<p>Pada joglo asli, tinggi tiap baris tiang berbeda. Cek hasilnya di tampilan 3D. Kalau pada satu lantai Anda hanya bisa memakai satu tinggi, catat ini sebagai penyederhanaan model.</p>
<p>Di bawah kolom, tambahkan <strong>Pondasi Setempat</strong>. Ini mewakili titik tumpu. Umpak batu sendiri tidak punya alat khusus di panduan LiteBIM, jadi sebutkan di catatan gambar.</p>

<h2>3. Dinding dalem dan lantai</h2>
<p>Artikel Andrianto (2025) di Jurnal Arsitektur Zonasi menjelaskan urutan ruang joglo bangsawan: pendopo di depan, pringgitan, emperan, lalu omah njero dengan senthong kiwo, tengah, dan tengen. Untuk latihan, modelkan bagian rumah induk saja.</p>
<ol>
<li>Di menu <strong>Arsitektur</strong>, pilih <strong>Dinding</strong>. Atur <strong>Tinggi dinding baru</strong> dan <strong>Tebal</strong> dulu.</li>
<li>Gambar dinding keliling rumah induk, lalu dinding penyekat tiga senthong di sisi belakang.</li>
<li>Pasang <strong>Pintu</strong> dan <strong>Jendela</strong> setelah semua dinding selesai.</li>
<li>Buat pelat dengan <strong>Lantai</strong>.</li>
<li>Beri nama ruang dengan <strong>Ruang (manual)</strong>: dalem, senthong kiwo, senthong tengah, senthong tengen, emperan.</li>
</ol>
<p>Kalau Anda ingin menambah pendopo, ingat bahwa pendopo adalah ruang terbuka tanpa dinding. Cukup kolom, lantai, dan atap.</p>

<h2>4. Atap: pendekatan, bukan tiruan</h2>
<p>Panduan LiteBIM menyebut dua alat: <strong>Atap</strong> untuk denah persegi dan <strong>Atap (polyline)</strong> untuk denah yang tidak persegi. Halaman produk Octonaut menulis bahwa atapnya otomatis berbentuk perisai atau pelana dan mengikuti bentuk denah.</p>
<p>Atap perisai punya satu kemiringan di semua sisi. Atap joglo berbeda dalam tiga hal:</p>
<ul>
<li><strong>Patah bertingkat.</strong> Ada tiga susun (brunjung, pananggap, emperan) dengan kemiringan berbeda.</li>
<li><strong>Sangat curam di tengah.</strong> Bagian di atas soko guru adalah yang paling curam di antara atap rumah Jawa, menurut Wikipedia.</li>
<li><strong>Struktur di bawahnya.</strong> Tumpang sari dan langit-langit piramida terbaliknya tidak tergambar oleh pelat atap biasa.</li>
</ul>
<p>Pendekatan yang aman adalah satu <strong>Atap</strong> perisai di atas seluruh denah 12 × 12 m. Hasilnya benar untuk luas tutupan dan RAB kasar, tetapi siluetnya lebih landai dan rata. Ingin siluet yang lebih mirip? Cobalah membuat level baru dengan <strong>+ Tambah lantai</strong>. Lalu tempatkan atap perisai kedua yang lebih kecil di atas area soko guru. Periksa hasilnya di 3D dan jangan hitung atap ganda di RAB. Untuk langit-langit, <strong>Plafon</strong> ada di menu yang sama, tetapi hanya mewakili bidang datar.</p>

<figure><svg viewBox="0 0 680 260" xmlns="http://www.w3.org/2000/svg" font-family="IBM Plex Sans,system-ui,sans-serif"><rect width="680" height="260" fill="#F7F1E3"/><text x="170" y="24" text-anchor="middle" font-size="14" fill="#141922">Atap joglo (skema)</text><polygon points="40,200 90,170 130,140 160,60 180,60 210,140 250,170 300,200" fill="#E2C48F" stroke="#141922" stroke-width="2"/><line x1="130" y1="140" x2="210" y2="140" stroke="#E8833A" stroke-width="2" stroke-dasharray="5 4"/><line x1="90" y1="170" x2="250" y2="170" stroke="#E8833A" stroke-width="2" stroke-dasharray="5 4"/><line x1="40" y1="215" x2="300" y2="215" stroke="#141922"/><text x="170" y="240" text-anchor="middle" font-size="12" fill="#141922">tiga susun, kemiringan berbeda</text><text x="510" y="24" text-anchor="middle" font-size="14" fill="#141922">Atap perisai (pendekatan)</text><polygon points="380,200 490,110 530,110 640,200" fill="#C9A063" stroke="#141922" stroke-width="2"/><line x1="380" y1="215" x2="640" y2="215" stroke="#141922"/><text x="510" y="240" text-anchor="middle" font-size="12" fill="#1F5FD1">satu kemiringan, siluet lebih rendah</text></svg><figcaption>Tampak skematis, tanpa skala: atap joglo bertingkat dibanding atap perisai satu kemiringan. Ilustrasi Octonaut.</figcaption></figure>

<h2>5. Tampak, potongan, dan lembar gambar</h2>
<ol>
<li>Buka tampilan <strong>3D</strong> dan cek <strong>Depan</strong>, <strong>Belakang</strong>, <strong>Kiri</strong>, <strong>Kanan</strong>, dan <strong>Potongan</strong>. Kesalahan tinggi kolom atau atap paling cepat terlihat di sini.</li>
<li>Tambahkan <strong>Garis potongan</strong> dari menu Anotasi melintang tepat di tengah soko guru. Potongan ini yang paling menjelaskan struktur joglo.</li>
<li>Susun tampak, potongan, dan denah di <strong>Lembar Kerja (Sheet)</strong>.</li>
</ol>
<p>Karena atap disederhanakan, tulis catatan di lembar gambar: "atap dimodelkan sebagai pendekatan". Untuk aturan menyusun lembar, baca <a href="/belajar/gambar-kerja-arsitektur/">gambar kerja arsitektur</a>.</p>

<h2>6. Kuantitas dan RAB</h2>
<p>Buka <strong>Schedule / kuantitas</strong> untuk daftar elemen, lalu buka RAB untuk perkiraan biaya. Menurut halaman produk Octonaut, RAB LiteBIM dihitung otomatis dari model dengan harga satuan acuan daerah (IKK) dan bisa diekspor ke Excel.</p>
<p>Periksa dua hal. Pertama, harga satuan kolom kayu jati berukuran besar tidak sama dengan kolom rumah biasa, jadi sesuaikan item pekerjaannya. Kedua, kalau Anda membuat atap kedua di level baru, pastikan luas atap tidak terhitung dua kali. Cara membaca RAB dari model ada di <a href="/belajar/cara-menghitung-rab-rumah/">cara menghitung RAB rumah</a>.</p>
<p>Simpan dengan <strong>Simpan ke file</strong>. Untuk dibuka di aplikasi lain, pakai <strong>Ekspor IFC</strong> atau <strong>Ekspor DXF</strong>.</p>

<h2>Pelajaran untuk merancang hari ini</h2>
<ul>
<li><strong>Struktur dulu, ruang kemudian.</strong> Joglo mengajarkan bahwa modul tiang menentukan denah. Pada rumah baru, tetapkan jarak kolom sebelum menggambar dinding.</li>
<li><strong>Tahu batas alat.</strong> Model BIM ringan bagus untuk denah, kuantitas, dan biaya. Bentuk khusus seperti tumpang sari perlu gambar detail atau aplikasi lain lewat IFC.</li>
<li><strong>Catat penyederhanaan.</strong> Model yang jujur menulis bagian mana yang didekati. Ini mencegah salah baca di lapangan.</li>
<li><strong>Pakai tipe berulang.</strong> Tiga ukuran tiang yang disimpan sebagai tipe membuat perubahan desain cepat dan RAB konsisten.</li>
</ul>
""",
    quiz=[
        ("Apa tiga susun atap joglo menurut Subiyantoro?", "Brunjung di puncak, pananggap di tengah, dan emperan di bagian luar."),
        ("Mengapa atap perisai di LiteBIM hanya pendekatan untuk joglo?", "Atap perisai punya satu kemiringan, sedangkan atap joglo patah bertingkat, paling curam di atas soko guru, dan punya tumpang sari di bawahnya."),
        ("Apa yang perlu dicek di RAB kalau Anda membuat atap kedua di level baru?", "Pastikan luas atap tidak terhitung dua kali, dan sesuaikan harga satuan kolom kayu besar."),
    ],
    faq=[
        ("Bisakah membuat model rumah joglo 3D secara gratis?", "LiteBIM berjalan di browser dan dibuka dengan login akun Gmail. Kolom, dinding, lantai, dan atap perisai bisa dimodelkan, tetapi atap joglo bertingkat hanya bisa didekati."),
        ("Berapa ukuran soko guru rumah joglo?", "Tidak ada satu ukuran baku. Ukuran tiang saka guru umumnya antara 12 × 12 cm dan 40 × 40 cm, dan satu joglo yang diteliti memakai 25 × 25 cm setinggi 5,5 m."),
        ("Apa bedanya atap joglo dan atap limasan?", "Joglo punya tumpang sari di atas empat soko guru dan atap tengah yang sangat curam dengan susun bertingkat. Limasan tidak memakai tumpang sari dan atapnya lebih sederhana."),
        ("Apakah model joglo dari LiteBIM bisa dibuka di Revit atau ArchiCAD?", "Model bisa diekspor ke IFC, format terbuka yang dibaca banyak aplikasi BIM. Detail seperti tumpang sari sebaiknya dilengkapi di aplikasi lanjutan."),
    ],
    sources=[
        ("https://core.ac.uk/download/12239258.pdf", "The Interpretation of Joglo Building House Art in the Javanese Cultural Tradition", "MUDRA Journal of Art and Culture (Subiyantoro, 2011)", "Nama saka guru, saka pananggap, saka emper, ukuran tinggi dan penampang tiang, tiga susun atap brunjung, pananggap, emperan."),
        ("https://en.wikipedia.org/wiki/Joglo", "Joglo", "Wikipedia", "Nama dari bentuk atap, tiang terdalam paling tinggi, atap tengah paling curam, tumpang sari dan langit-langit piramida terbalik."),
        ("https://en.wikipedia.org/wiki/Saka_guru", "Saka guru", "Wikipedia", "Empat tiang utama, rentang ukuran tiang 12 × 12 sampai 40 × 40 cm, umpak batu."),
        ("https://ejournal.upi.edu/index.php/jaz/article/download/77835/33377", "The Philosophy of the Joglo House", "Jurnal Arsitektur Zonasi (Andrianto, 2025)", "Urutan ruang pendopo, pringgitan, emperan, omah njero, senthong kiwo, tengah, tengen."),
        ("https://www.goodnewsfromindonesia.id/ragam/budaya/struktur-rumah-joglo-fungsinya", "Dari Pendopo hingga Gandhok, Inilah Bagian Tata Letak Ruang Rumah Joglo dan Fungsinya", "Good News From Indonesia", "Pendopo sebagai paviliun terbuka tanpa dinding."),
        ("https://jurnal.unmer.ac.id/index.php/jam/article/download/1957/1276", "Bangunan Rumah Tinggal Tradisional Jawa Tengah", "MINTAKAT Jurnal Arsitektur (Trisulowati, 2003)", "Empat soko guru dan tumpang sari yang melebar ke atas."),
    ],
)
