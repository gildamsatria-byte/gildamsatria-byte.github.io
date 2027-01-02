#!/usr/bin/env python3
"""Terbitkan seri Arsitektur Nusantara sesuai jadwal.

Pakai (dari akar repo): python3 _terjadwal/nusantara/publish.py [--today YYYY-MM-DD]
Tanpa --today, tanggal hari ini diambil di zona Asia/Jakarta.

Setiap kali dijalankan, skrip ini:
- menulis ulang semua artikel seri yang tanggal terbitnya <= hari ini ke belajar/<slug>/index.html
  (tautan antar-artikel hanya aktif bila tujuannya sudah terbit),
- memperbarui bagian seri di belajar/index.html (kartu + ItemList JSON-LD),
- menambah URL ke sitemap.xml, baris ke llms.txt, dan tautan di unit Jalur Arsitek.
Skrip ini aman dijalankan berulang (idempoten). Artikel yang belum jadwalnya tidak ditulis.
"""
import datetime, html, json, os, re, runpy, sys
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
SITE = 'https://octonaut.id'
TOTAL = 24

SCHEDULE = [
    ('arsitektur-nusantara', '2026-12-23'),
    ('rumah-joglo', '2026-12-24'),
    ('rumah-panggung', '2026-12-25'),
    ('rumah-gadang', '2026-12-26'),
    ('tongkonan', '2026-12-27'),
    ('maclaine-pont-dan-karsten', '2026-12-28'),
    ('rumah-kayu-tahan-gempa', '2026-12-29'),
    ('rumah-adat-nias', '2026-12-30'),
    ('sejarah-arsitektur-indonesia', '2026-12-31'),
    ('mbaru-niang-wae-rebo', '2027-01-01'),
    ('atap-dan-tritisan-rumah-tropis', '2027-01-02'),
    ('rumah-honai', '2027-01-03'),
    ('soejoedi-dan-gedung-dpr-mpr', '2027-01-04'),
    ('masjid-agung-demak-dan-atap-tumpang', '2027-01-05'),
    ('friedrich-silaban-dan-masjid-istiqlal', '2027-01-06'),
    ('rumah-betang-dan-lamin', '2027-01-07'),
    ('ventilasi-silang', '2027-01-08'),
    ('rumah-adat-bugis', '2027-01-09'),
    ('model-rumah-joglo-di-litebim', '2027-01-10'),
    ('rumah-bali-asta-kosala-kosali', '2027-01-11'),
    ('rumah-bambu-dan-kayu', '2027-01-12'),
    ('mangunwijaya-dan-kampung-kali-code', '2027-01-13'),
    ('rumah-tropis-tipe-36', '2027-01-14'),
    ('hbim-dan-cagar-budaya', '2027-01-15'),
]
assert len(SCHEDULE) == TOTAL
HUB = 'arsitektur-nusantara'

# Short YouTube pasangan tiap artikel (urutan = nomor bagian), playlist seri.
PLAYLIST = 'https://www.youtube.com/playlist?list=PLBp3xUXX9Ec0'
VIDEOS = [
    ('WEijhdFV7oQ', '2026-12-22T18:45:15-08:00', 'Kenapa Rumah Adat Beratap Besar & Berkaki? 5 Cirinya'),
    ('1qJWrp2MWDs', '2026-12-22T18:47:45-08:00', 'Rahasia Struktur Rumah Joglo: Soko Guru & Tumpang Sari'),
    ('t2GCvdiAUIM', '2026-12-22T19:27:26-08:00', 'Kenapa Rumah Adat Pakai Panggung? 5 Alasannya'),
    ('Y2e-_v6dlxc', '2026-12-22T19:28:05-08:00', 'Di Balik Atap Rumah Gadang: 5 Rahasia Strukturnya'),
    ('JMAM0mBmRFI', '2026-12-22T19:30:29-08:00', 'Kenapa Atap Tongkonan Seperti Perahu? Rumah Toraja'),
    ('ADIcPQiL__0', '2026-12-22T19:29:04-08:00', 'Atap Adat, Teknik Modern: Aula ITB & Pasar Gede Solo'),
    ('SFUZuitBBhk', '2026-12-22T19:29:37-08:00', 'Rumah Kayu Kebal Gempa? 5 Pelajaran dan Batasnya'),
    ('yHTsdSGvBdw', '2026-12-22T19:30:57-08:00', 'Kenapa Tiang Rumah Nias Dipasang Miring? 5 Kuncinya'),
    ('sFrb11xzOl4', '2026-12-22T19:31:26-08:00', 'Dari Rumah Tiang sampai Istiqlal: 5 Masa Arsitektur Indonesia'),
    ('OJZ3qxNNb5s', '2026-12-22T19:32:15-08:00', 'Rumah Kerucut 5 Lantai? Mbaru Niang Wae Rebo'),
    ('nnDVsGXuH4k', '2026-12-22T19:32:44-08:00', 'Rumah Tropis Mulai dari Atap: Cara Hitung Tritisan'),
    ('7Zlb3AwPMAI', '2026-12-22T19:33:10-08:00', 'Rumah Tanpa Jendela di Pegunungan? Honai Papua'),
    ('YRsIUCWhmHA', '2026-12-22T19:33:41-08:00', 'Atap Gedung DPR Tanpa Tiang? Ide dari Cetakan Serabi'),
    ('4fK79zZLR_c', '2026-12-22T19:34:37-08:00', 'Masjid Tanpa Kubah, Atapnya Bersusun: Masjid Agung Demak'),
    ('LOzSpNUknwI', '2026-12-22T19:35:04-08:00', 'Masjid Raksasa Tanpa AC? Gagasan Silaban di Istiqlal'),
    ('FWuIx7worus', '2026-12-22T19:35:30-08:00', 'Satu Rumah untuk Satu Kampung? Rumah Betang & Lamin'),
    ('ZJT-DcYSJyU', '2026-12-22T19:35:56-08:00', 'Rumah Adat Sejuk Tanpa Mesin? 5 Kunci Ventilasi Silang'),
    ('fIsbWTCA52Q', '2026-12-22T19:36:47-08:00', 'Rumah yang Bisa Pindah Alamat? Rumah Adat Bugis'),
    ('SanMJ0WNnYw', '2026-12-22T19:37:17-08:00', 'Cara Memodelkan Rumah Joglo di LiteBIM: Soko Guru sampai RAB'),
    ('LVqBpwAaJzY', '2026-12-22T19:37:47-08:00', 'Rumah Bali Diukur Pakai Tubuh? Asta Kosala Kosali'),
    ('jREWXPxvP30', '2026-12-22T20:32:10-08:00', 'Rumah Bambu Pasti Cepat Rusak? 5 Kunci agar Awet'),
    ('1keMrCdxdLo', '2026-12-22T20:32:42-08:00', 'Kampung Tepi Kali Raih Aga Khan? Mangunwijaya & Kali Code'),
    ('B2JkCrByJdg', '2026-12-22T20:33:27-08:00', 'Rumah Tipe 36 Bisa Tetap Sejuk? 5 Prinsip Rumah Nusantara'),
    ('mkDw9ojS-XQ', '2026-12-22T20:33:59-08:00', 'Bangunan Lama Diukur Jadi BIM? HBIM & Cagar Budaya'),
]
assert len(VIDEOS) == TOTAL

UNITS = {
    '003': ('N.71ARS00.003.3', 'Melakukan Proses Perancangan Arsitektur'),
    '004': ('N.71ARS00.004.1', 'Melakukan Integrasi Pengetahuan Perancangan Arsitektur'),
    '006': ('N.71ARS00.006.1', 'Mengevaluasi Integrasi Sistem Struktur pada Rancangan Arsitektur'),
    '009': ('N.71ARS00.009.1', 'Mengevaluasi Integrasi Sistem Kinerja Lingkungan pada Rancangan Arsitektur'),
    '012': ('N.71ARS00.012.1', 'Membuat Gambar Arsitektur'),
    '017': ('N.71ARS00.017.1', 'Mengawasi Pekerjaan Selubung Bangunan'),
    '019': ('N.71ARS00.019.1', 'Mengevaluasi Unsur Pasca Huni (Post-Occupancy) pada Rancangan Arsitektur'),
}
KEPMEN = 'https://jdih.kemnaker.go.id/peraturan/detail/3037/keputusan-menteri-ketenagakerjaan-nomor-120-tahun-2026'
BULAN = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember']
AUTHOR = {"@type": "Person", "@id": "https://octonaut.id/penulis/gildam-satria/#person", "name": "Gildam Satria",
          "honorificPrefix": "Ar.", "honorificSuffix": "S.T., M.T., IPM, IAI", "jobTitle": "Arsitek",
          "url": "https://octonaut.id/penulis/gildam-satria/",
          "sameAs": ["https://www.linkedin.com/in/gildam-satria-751ba28b/"], "worksFor": {"@id": "https://octonaut.id/#org"}}
PUBLISHER = {"@type": "Organization", "@id": "https://octonaut.id/#org", "name": "Octonaut", "url": "https://octonaut.id/",
             "logo": {"@type": "ImageObject", "url": "https://octonaut.id/logo.png"}}
ARROW = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'


def esc(s):
    return html.escape(s, quote=True)


def strip(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s)).strip()


def tgl(d):
    y, m, dd = d.split('-')
    return f'{int(dd)} {BULAN[int(m) - 1]} {y}'


def load():
    arts = {}
    for i, (slug, date) in enumerate(SCHEDULE):
        a = runpy.run_path(os.path.join(HERE, 'content', slug + '.py'))['ARTICLE']
        assert a['slug'] == slug, slug
        a['date'] = date
        a['no'] = i + 1
        arts[slug] = a
    return arts


def head_gtag():
    s = open(os.path.join(REPO, 'belajar', 'sejarah-arsitektur-gotik', 'index.html'), encoding='utf-8').read()
    return s[s.index('<head>') + len('<head>\n'):s.index('<meta charset="utf-8">')]


def resolve_links(text, live):
    def rep(m):
        slug, label = m.group(1), m.group(2)
        if slug in live:
            return f'<a href="/belajar/{slug}/">{label}</a>'
        return label
    return re.sub(r'\{\{L:([^|}]+)\|([^}]+)\}\}', rep, text)


def hub_list(arts, live):
    items = []
    for slug, _ in SCHEDULE:
        if slug == HUB or slug not in live:
            continue
        a = arts[slug]
        items.append(f'<li><a href="/belajar/{slug}/">{esc(a["h1"])}</a></li>')
    rest = TOTAL - len(live)
    tail = (f'<p>{rest} bagian lagi terbit setiap hari. Daftar ini bertambah setiap kali bagian baru terbit.</p>'
            if rest else '')
    if not items:
        return ('<section aria-label="Daftar seri"><h2>Daftar bagian seri</h2>'
                f'<p>Ini bagian pertama dari {TOTAL} bagian seri Arsitektur Nusantara. Bagian berikutnya terbit setiap hari, mulai besok dengan rumah joglo.</p></section>')
    return '<section aria-label="Daftar seri"><h2>Daftar bagian seri</h2><ol>' + ''.join(items) + '</ol>' + tail + '</section>'


def render(a, arts, live, gtag):
    slug = a['slug']
    url = f'{SITE}/belajar/{slug}/'
    code, utitle = UNITS[a['unit']]
    body = resolve_links(a['body'].strip(), live)
    lede = resolve_links(a['lede'], live)
    if slug == HUB:
        body += '\n\n' + hub_list(arts, live)
    faq_ld = {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(ans)}} for q, ans in a['faq']]}
    graph = [
        {"@type": "Article", "headline": a['h1'], "description": a['desc'], "inLanguage": "id-ID",
         "datePublished": a['date'], "dateModified": a['date'], "author": AUTHOR, "publisher": PUBLISHER,
         "image": "https://octonaut.id/og.jpg", "mainEntityOfPage": url, "isPartOf": {"@type": "CreativeWorkSeries", "name": "Seri Arsitektur Nusantara"},
         "about": [{"@type": "Thing", "name": "Arsitektur nusantara"}, {"@type": "Thing", "name": f"SKKNI Arsitektur unit {a['unit']} {utitle}"}]},
        faq_ld,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Beranda", "item": "https://octonaut.id/"},
            {"@type": "ListItem", "position": 2, "name": "Belajar", "item": "https://octonaut.id/belajar/"},
            {"@type": "ListItem", "position": 3, "name": "Arsitektur Nusantara", "item": f"{SITE}/belajar/{HUB}/"},
            {"@type": "ListItem", "position": 4, "name": a['h1'], "item": url}]},
    ]
    vid, vup, vtitle = VIDEOS[a['no'] - 1]
    graph.append({"@type": "VideoObject", "@id": f"https://www.youtube.com/watch?v={vid}", "name": vtitle,
                  "description": f"Short 30 detik seri Arsitektur Nusantara bagian {a['no']}: {vtitle}. Pasangan artikel di octonaut.id.",
                  "thumbnailUrl": [f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"], "uploadDate": vup, "duration": "PT30S",
                  "contentUrl": f"https://www.youtube.com/watch?v={vid}", "embedUrl": f"https://www.youtube.com/embed/{vid}",
                  "inLanguage": "id", "publisher": {"@type": "Organization", "name": "Octonaut", "url": "https://octonaut.id/", "sameAs": ["https://www.youtube.com/@octonautid"]}})
    video_html = (f'<section class="yt-videos" aria-label="Video singkat">\n<h2>Video singkat</h2>\n'
                  f'<figure class="yt-video short"><div class="yt-frame"><iframe src="https://www.youtube.com/embed/{vid}" title="{esc(vtitle)}" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'
                  f'<figcaption>{esc(vtitle)} · <a href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noopener">Tonton di YouTube</a> · <a href="{PLAYLIST}" target="_blank" rel="noopener">Semua 24 video seri ini</a></figcaption></figure>\n</section>')
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace('</', '<\\/')
    facts = ''.join(f'<div><b>{esc(n)}</b><span>{esc(t)}</span></div>' for n, t in a['facts'])
    quiz = '\n'.join(f'<details><summary>{q}</summary><p>{ans}</p></details>' for q, ans in a['quiz'])
    faq = '\n'.join(f'<details><summary>{q}</summary><p>{ans}</p></details>' for q, ans in a['faq'])
    srcs = ''.join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(t)}</a>, {esc(p)}: {esc(w)}.</li>' for u, t, p, w in a['sources'])
    order = [s for s, _ in SCHEDULE if s in live]
    i = order.index(slug)
    prev_ = order[i - 1] if i > 0 else None
    next_ = order[i + 1] if i + 1 < len(order) else None
    pn = ''
    if prev_ or next_:
        pn = '<div class="pn">'
        if prev_:
            pn += f'<a class="prev" href="/belajar/{prev_}/"><small>← Bagian {arts[prev_]["no"]}</small>{esc(arts[prev_]["title"].split(":")[0])}</a>'
        if next_:
            pn += f'<a class="next" href="/belajar/{next_}/"><small>Bagian {arts[next_]["no"]} →</small>{esc(arts[next_]["title"].split(":")[0])}</a>'
        pn += '</div>'
    hub_link = '' if slug == HUB else f' · <a href="/belajar/{HUB}/">Pengantar dan daftar seri</a>'
    full = a['title'] + ' · Octonaut'
    title = esc(full if len(full) <= 60 else a['title'])
    desc = esc(a['desc'])
    return f'''<!doctype html>
<html lang="id">
<head>
{gtag}<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#0F141C">
<meta property="og:type" content="article">
<meta property="og:locale" content="id_ID">
<meta property="og:site_name" content="Octonaut">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://octonaut.id/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Logo Octonaut: gurita berhelm proyek, BIM · Architecture · Construction">
<meta property="article:published_time" content="{a['date']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap">
<link rel="stylesheet" href="../belajar.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<div class="wrap">

<header class="nav">
<a class="logo" href="/"><img src="/logo-mark.svg" width="40" height="39" alt="" aria-hidden="true"><span>OCTONAUT</span></a>
<nav aria-label="Navigasi utama">
<a href="/#produk">Produk</a>
<a href="/academy/">Octonaut Academy</a>
<a class="btn" href="/#produk">Buka aplikasi</a>
</nav>
</header>

<section class="phead">
<div class="crumbs"><a href="/">Beranda</a> / <a href="/belajar/">Belajar</a> / <a href="/belajar/{HUB}/">Arsitektur Nusantara</a> / <a href="/academy/arsitek/#unit-{a['unit']}">Unit {a['unit']}</a></div>
<span class="tag" style="align-self:flex-start;color:var(--accent)">{esc(a['tag'])}</span>
<h1>{esc(a['h1'])}</h1>
<p class="lede">{lede}</p>
<div class="meta"><span>Ditulis oleh <a href="/penulis/gildam-satria/" rel="author">Ar. Gildam Satria, S.T., M.T., IPM, IAI</a> · <a href="https://www.linkedin.com/in/gildam-satria-751ba28b/" target="_blank" rel="noopener">LinkedIn</a></span><span>Terbit {tgl(a['date'])}</span><span>Seri Arsitektur Nusantara · bagian {a['no']} dari {TOTAL}{hub_link}</span></div>
</section>

<main class="article">
<article class="prose">

<div class="fact">{facts}</div>

{body}

<section class="quiz" aria-label="Cek pemahaman">
<h2>Cek pemahaman</h2>
<p>Jawab dulu dalam hati, lalu buka jawabannya.</p>
{quiz}
</section>

<section class="quiz faq" aria-label="Pertanyaan umum">
<h2>Pertanyaan yang sering diajukan</h2>
{faq}
</section>

<aside class="note">Artikel ini mendukung unit <a href="/academy/arsitek/#unit-{a['unit']}">{code} {esc(utitle)}</a> di SKKNI bidang Arsitektur (<a href="{KEPMEN}" target="_blank" rel="noopener">Kepmenaker No. 120 Tahun 2026</a>). Materi ringkas, latihan, video, dan rujukan unit ada di <a href="/academy/arsitek/">Jalur Arsitek</a>. Octonaut Academy adalah media belajar mandiri, bukan pelatihan atau sertifikasi resmi.</aside>

{pn}

<aside class="cta-kalk" aria-label="Kalkulator lahan"><p><strong>Merancang rumah atau bangunan kecil?</strong> Cek batas luas bangunan (KDB, KLB, KDH, GSB) dan perkiraan biaya bangun lahan Anda di Kalkulator Octonaut, gratis tanpa login.</p><a href="/kalkulator/" data-cta="bawah">Buka kalkulator →</a></aside>

{video_html}

<aside class="yt-cta"><p>Lebih mudah dengan video? Tonton ke-24 video singkat seri Arsitektur Nusantara dalam satu playlist di YouTube.</p><a class="yt" href="{PLAYLIST}" target="_blank" rel="noopener"><svg width="30" height="30" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#fff"/><path d="M10 8.2v7.6l6-3.8z" fill="#FF0033"/></svg><span>Buka playlist <small>@octonautid</small></span></a></aside>
<aside class="author-card" aria-label="Tentang penulis"><b>Tentang penulis.</b> <a href="/penulis/gildam-satria/" rel="author">Ar. Gildam Satria, S.T., M.T., IPM, IAI</a> adalah arsitek yang menyusun aplikasi dan materi belajar Octonaut. <a href="https://www.linkedin.com/in/gildam-satria-751ba28b/" target="_blank" rel="noopener">Profil LinkedIn</a>.</aside>
<section class="sources">
<h2>Sumber</h2>
<ul>{srcs}<li>Ilustrasi dan tabel disusun Octonaut dari sumber di atas. Angka yang sumbernya berbeda ditulis sebagai rentang atau disebut sumbernya.</li></ul>
</section>
<div class="more"><a class="fill" href="/academy/arsitek/#unit-{a['unit']}">Unit {a['unit']} di Jalur Arsitek</a><a href="/belajar/">Semua artikel</a><a href="https://www.youtube.com/@octonautid" target="_blank" rel="noopener">Kanal YouTube Octonaut</a></div>
</article>
</main>

<footer>
<div class="row">
<div><b>OCTONAUT</b><span>Alat bantu sederhana untuk arsitek dan kontraktor.</span></div>
<nav aria-label="Tautan footer">
<a href="/">Beranda</a>
<a href="/belajar/">Belajar</a>
<a href="https://litebim.octonaut.id/">LiteBIM</a>
<a href="https://studio.octonaut.id/">Octopus Studio</a>
<a href="https://www.tiktok.com/@octopusarsitek" rel="me noopener" target="_blank">TikTok</a>
<a href="https://www.youtube.com/@octonautid" rel="me noopener" target="_blank">YouTube</a>
</nav>
</div>
<div class="fine"><span>© {a['date'][:4]} Octonaut</span><span>Artikel ini bersifat edukasi. Untuk keputusan proyek, pakai peraturan, SNI, dan dokumen kontrak yang berlaku.</span></div>
</footer>

</div>
</body>
</html>
'''


def rw(path, fn):
    p = os.path.join(REPO, path)
    s = open(p, encoding='utf-8').read()
    n = fn(s)
    if n != s:
        open(p, 'w', encoding='utf-8').write(n)
        return True
    return False


def update_index(arts, live):
    start, end = '<!-- seri-nusantara:mulai -->', '<!-- seri-nusantara:selesai -->'
    cards = ''.join(
        f'<a class="post" href="/belajar/{s}/"><div class="in"><span class="tag">NUSANTARA · {arts[s]["no"]}/{TOTAL}</span>'
        f'<h3>{esc(arts[s]["h1"])}</h3><p>{esc(arts[s]["desc"])}</p></div><div class="go"><span>BACA</span>{ARROW}</div></a>\n'
        for s, _ in SCHEDULE if s in live)
    block = (f'{start}\n<section class="group" id="arsitektur-nusantara">\n<h2>Seri Arsitektur Nusantara</h2>\n'
             f'<p>Rumah adat, prinsip rumah tropis, dan tokoh arsitek Indonesia dibaca dari sudut arsitek: struktur, ukuran, iklim, dan pelajarannya untuk merancang hari ini. '
             f'{len(live)} dari {TOTAL} bagian sudah terbit, bagian baru setiap hari. Bagian dari <a href="/academy/arsitek/">Jalur Arsitek</a>.</p>\n'
             f'<div class="posts">\n{cards}</div>\n</section>\n{end}')

    def fn(s):
        if start in s:
            s = s[:s.index(start)] + block + s[s.index(end) + len(end):]
        else:
            anchor = '<section class="group">\n<h2>Praktik arsitek</h2>'
            assert anchor in s
            s = s.replace(anchor, block + '\n' + anchor, 1)
        m = re.search(r'(<script type="application/ld\+json">)(.*?"@type": *"ItemList".*?)(</script>)', s, re.S)
        if m:
            data = json.loads(m.group(2))
            lists = [data] if data.get('@type') == 'ItemList' else [g for g in data.get('@graph', []) if g.get('@type') == 'ItemList']
            if lists:
                il = lists[0]
                items = il['itemListElement']
                urls = {it['url'] for it in items}
                for sl, _ in SCHEDULE:
                    u = f'{SITE}/belajar/{sl}/'
                    if sl in live and u not in urls:
                        items.append({"@type": "ListItem", "url": u, "name": arts[sl]['h1'], "position": len(items) + 1})
                il['numberOfItems'] = len(items)
                s = s[:m.start(2)] + json.dumps(data, ensure_ascii=False) + s[m.end(2):]
        return s
    return rw('belajar/index.html', fn)


def update_sitemap(arts, live):
    def fn(s):
        for sl, d in SCHEDULE:
            u = f'{SITE}/belajar/{sl}/'
            if sl in live and f'<loc>{u}</loc>' not in s:
                s = s.replace('</urlset>', f'  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n</urlset>')
        return s
    return rw('sitemap.xml', fn)


def update_llms(arts, live):
    start, end = '<!-- seri-nusantara:mulai -->', '<!-- seri-nusantara:selesai -->'
    lines = '\n'.join(
        f'- [{arts[s]["h1"]}]({SITE}/belajar/{s}/): Seri Arsitektur Nusantara bagian {arts[s]["no"]} dari {TOTAL} (unit {arts[s]["unit"]} Jalur Arsitek). {arts[s]["desc"]}'
        for s, _ in SCHEDULE if s in live)
    block = f'{start}\n{lines}\n{end}'

    def fn(s):
        if start in s:
            return s[:s.index(start)] + block + s[s.index(end) + len(end):]
        anchor = 'https://octonaut.id/belajar/sejarah-arsitektur-renaisans-sampai-neoklasik/)'
        i = s.index(anchor)
        j = s.index('\n', i)
        return s[:j + 1] + block + '\n' + s[j + 1:]
    return rw('llms.txt', fn)


def update_academy(arts, live):
    def fn(s):
        for sl, _ in SCHEDULE:
            if sl not in live:
                continue
            a = arts[sl]
            href = f'/belajar/{sl}/'
            m = re.search(r'<article class="unit[^"]*" id="unit-' + a['unit'] + r'">.*?</article>', s, re.S)
            assert m, a['unit']
            art = m.group(0)
            if f'href="{href}"' in art:
                continue
            li = f'<li><span class="k">Artikel</span><a href="{href}">Arsitektur Nusantara {a["no"]}/{TOTAL}: {esc(a["h1"])}</a></li>'
            ul = art.index('<ul class="ul">')
            ue = art.index('</ul>', ul)
            seg = art[ul:ue]
            k = seg.find('<li><span class="k">Video')
            k2 = seg.find('<li><span class="k">Playlist')
            k = min([x for x in (k, k2) if x >= 0], default=-1)
            pos = ul + (k if k >= 0 else len(seg))
            art = art[:pos] + li + art[pos:]
            s = s[:m.start()] + art + s[m.end():]
        return s
    return rw('academy/arsitek/index.html', fn)


def main():
    today = None
    if '--today' in sys.argv:
        today = sys.argv[sys.argv.index('--today') + 1]
    if not today:
        today = datetime.datetime.now(ZoneInfo('Asia/Jakarta')).date().isoformat()
    arts = load()
    live = {s for s, d in SCHEDULE if d <= today}
    gtag = head_gtag()
    changed = []
    for s in sorted(live, key=lambda x: arts[x]['no']):
        p = os.path.join(REPO, 'belajar', s, 'index.html')
        os.makedirs(os.path.dirname(p), exist_ok=True)
        new = render(arts[s], arts, live, gtag)
        old = open(p, encoding='utf-8').read() if os.path.exists(p) else None
        if new != old:
            open(p, 'w', encoding='utf-8').write(new)
            changed.append(p)
    if live:
        for f, name in ((update_index, 'belajar/index.html'), (update_sitemap, 'sitemap.xml'),
                        (update_llms, 'llms.txt'), (update_academy, 'academy/arsitek/index.html')):
            if f(arts, live):
                changed.append(name)
    print(f'hari ini {today}: {len(live)}/{TOTAL} terbit; berubah: {len(changed)} file')
    for c in changed:
        print(' -', os.path.relpath(os.path.join(REPO, c), REPO))


if __name__ == '__main__':
    main()
