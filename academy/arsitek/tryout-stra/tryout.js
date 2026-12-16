/* Try Out Uji Kompetensi Arsitek (STRA) · Octonaut Academy
 * Tiga mode: simulasi lengkap (150 soal, pembahasan di akhir), latihan per modul, dan latihan cepat 20 soal
 * (pembahasan langsung setelah menjawab). Jawaban yang sedang berjalan disimpan di localStorage agar tidak hilang
 * bila halaman dimuat ulang. Tidak ada data yang dikirim ke server selain event ringkas Google Analytics.
 */
(function () {
  'use strict';
  var root = document.getElementById('tryout-app');
  if (!root || !window.STRA_SOAL || !window.STRA_MODUL) return;

  var SOAL = window.STRA_SOAL;
  var MODUL = window.STRA_MODUL;
  var KEY = 'octonaut-tryout-stra-v1';
  var BATAS = 70; // persen, ambang latihan yang dipakai Octonaut (bukan ketentuan resmi DAI)
  var MENIT_SIMULASI = 180;
  var HURUF = ['A', 'B', 'C', 'D'];

  var S = null; // sesi berjalan
  var timer = null;

  function esc(t) {
    return String(t).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function acak(a) {
    a = a.slice();
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; }
    return a;
  }
  function modulNama(id) { for (var i = 0; i < MODUL.length; i++) if (MODUL[i].id === id) return MODUL[i].nama; return ''; }
  function simpan() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }
  function muat() { try { return JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) { return null; } }
  function hapus() { try { localStorage.removeItem(KEY); } catch (e) {} }
  function riwayat() { try { return JSON.parse(localStorage.getItem(KEY + '-hasil') || '[]'); } catch (e) { return []; } }
  function lacak(nama, data) { if (typeof window.gtag === 'function') window.gtag('event', nama, data); }

  /* ---------- membuat sesi ---------- */
  function buatSesi(mode, modulId) {
    var idx = SOAL.map(function (_, i) { return i; });
    var pilih;
    if (mode === 'simulasi') {
      // urut per modul seperti ujian, soal di dalam modul diacak
      pilih = [];
      MODUL.forEach(function (m) { pilih = pilih.concat(acak(idx.filter(function (i) { return SOAL[i].m === m.id; }))); });
    } else if (mode === 'modul') {
      pilih = acak(idx.filter(function (i) { return SOAL[i].m === modulId; }));
    } else {
      pilih = acak(idx).slice(0, 20);
    }
    S = {
      mode: mode,
      modul: modulId || null,
      mulai: Date.now(),
      batas: mode === 'simulasi' ? Date.now() + MENIT_SIMULASI * 60000 : null,
      soal: pilih.map(function (i) { return { i: i, urut: acak([0, 1, 2, 3]), jawab: null, ragu: false }; }),
      pos: 0,
      selesai: false
    };
    simpan();
    lacak('tryout_stra_mulai', { mode: mode, modul: modulId || 0 });
    tampilSoal();
  }

  function judulMode() {
    if (S.mode === 'simulasi') return 'Simulasi lengkap';
    if (S.mode === 'modul') return 'Latihan modul ' + S.modul + ': ' + modulNama(S.modul);
    return 'Latihan cepat 20 soal';
  }

  /* ---------- layar awal ---------- */
  function tampilAwal() {
    berhentiTimer();
    var lanjut = muat();
    var hist = riwayat().slice(-5).reverse();
    var h = '';
    if (lanjut && !lanjut.selesai) {
      var dijawab = lanjut.soal.filter(function (x) { return x.jawab !== null; }).length;
      h += '<div class="to-resume"><div><b>Try out belum selesai</b><span>' + esc(lanjut.mode === 'simulasi' ? 'Simulasi lengkap' : lanjut.mode === 'modul' ? 'Latihan modul ' + lanjut.modul : 'Latihan cepat') + ' · ' + dijawab + ' dari ' + lanjut.soal.length + ' soal dijawab</span></div>' +
        '<div class="to-row"><button class="to-btn" data-act="lanjut">Lanjutkan</button><button class="to-btn ghost" data-act="buang">Buang</button></div></div>';
    }
    h += '<div class="to-modes">' +
      '<button class="to-mode main" data-act="simulasi"><b>Simulasi lengkap</b><span>150 soal dari 5 modul · ' + MENIT_SIMULASI + ' menit · nilai dan pembahasan di akhir</span></button>' +
      '<button class="to-mode" data-act="cepat"><b>Latihan cepat</b><span>20 soal acak dari semua modul · pembahasan langsung</span></button>' +
      '</div>';
    h += '<h3 class="to-h">Latihan per modul</h3><div class="to-mods">';
    MODUL.forEach(function (m) {
      var n = SOAL.filter(function (s) { return s.m === m.id; }).length;
      h += '<button class="to-mod" data-act="modul" data-m="' + m.id + '"><span class="to-no">Modul ' + m.id + '</span><b>' + esc(m.nama) + '</b><span>' + esc(m.isi) + '</span><span class="to-n">' + n + ' soal</span></button>';
    });
    h += '</div>';
    if (hist.length) {
      h += '<h3 class="to-h">Hasil terakhir di perangkat ini</h3><table class="to-tbl"><thead><tr><th>Tanggal</th><th>Mode</th><th>Benar</th><th>Nilai</th></tr></thead><tbody>';
      hist.forEach(function (r) {
        h += '<tr><td>' + esc(new Date(r.t).toLocaleDateString('id-ID', { day: 'numeric', month: 'short', year: 'numeric' })) + '</td><td>' + esc(r.mode) + '</td><td>' + r.benar + '/' + r.total + '</td><td><b>' + r.nilai + '</b></td></tr>';
      });
      h += '</tbody></table>';
    }
    root.innerHTML = h;
  }

  /* ---------- layar soal ---------- */
  function tampilSoal() {
    var x = S.soal[S.pos];
    var s = SOAL[x.i];
    var latihan = S.mode !== 'simulasi';
    var terjawab = x.jawab !== null;
    var dijawab = S.soal.filter(function (y) { return y.jawab !== null; }).length;
    var h = '<div class="to-top"><div><span class="to-no">' + esc(judulMode()) + '</span><b>Soal ' + (S.pos + 1) + ' dari ' + S.soal.length + '</b></div>' +
      '<div class="to-row">' + (S.batas ? '<span class="to-timer" id="to-timer"></span>' : '') + '<span class="to-cnt">' + dijawab + ' dijawab</span></div></div>' +
      '<div class="to-bar"><i style="width:' + (dijawab / S.soal.length * 100).toFixed(1) + '%"></i></div>' +
      '<div class="to-q"><span class="to-no">Modul ' + s.m + ' · ' + esc(modulNama(s.m)) + '</span><p>' + esc(s.q) + '</p><div class="to-opts" role="radiogroup">';
    x.urut.forEach(function (oi, k) {
      var cls = 'to-opt';
      if (x.jawab === oi) cls += ' on';
      if (latihan && terjawab) { if (oi === 0) cls += ' ok'; else if (x.jawab === oi) cls += ' bad'; }
      h += '<button class="' + cls + '" role="radio" aria-checked="' + (x.jawab === oi) + '" data-act="jawab" data-o="' + oi + '"' + (latihan && terjawab ? ' disabled' : '') + '><span class="to-l">' + HURUF[k] + '</span><span>' + esc(s.o[oi]) + '</span></button>';
    });
    h += '</div>';
    if (latihan && terjawab) {
      h += '<div class="to-exp ' + (x.jawab === 0 ? 'ok' : 'bad') + '"><b>' + (x.jawab === 0 ? 'Benar.' : 'Kurang tepat. Jawaban: ' + esc(s.o[0])) + '</b><p>' + esc(s.e) + '</p></div>';
    }
    h += '</div><div class="to-nav">' +
      '<button class="to-btn ghost" data-act="prev"' + (S.pos === 0 ? ' disabled' : '') + '>&larr; Sebelumnya</button>' +
      (S.mode === 'simulasi' ? '<button class="to-btn ghost' + (x.ragu ? ' flag' : '') + '" data-act="ragu">' + (x.ragu ? 'Ditandai ragu' : 'Tandai ragu') + '</button>' : '') +
      (S.pos < S.soal.length - 1 ? '<button class="to-btn" data-act="next">Berikutnya &rarr;</button>' : '<button class="to-btn" data-act="selesai">Selesai dan lihat nilai</button>') +
      '</div>';
    // peta soal
    h += '<details class="to-map"' + (S.mode === 'simulasi' ? ' open' : '') + '><summary>Peta soal</summary><div class="to-grid">';
    S.soal.forEach(function (y, k) {
      var c = 'to-cell';
      if (y.jawab !== null) c += ' done';
      if (latihan && y.jawab !== null) c += y.jawab === 0 ? ' ok' : ' bad';
      if (y.ragu) c += ' flag';
      if (k === S.pos) c += ' cur';
      h += '<button class="' + c + '" data-act="ke" data-k="' + k + '" aria-label="Soal ' + (k + 1) + '">' + (k + 1) + '</button>';
    });
    h += '</div></details><div class="to-foot"><button class="to-link" data-act="keluar">Keluar ke menu try out</button><button class="to-link" data-act="selesai">Akhiri sekarang</button></div>';
    root.innerHTML = h;
    if (S.batas) mulaiTimer();
  }

  /* ---------- waktu ---------- */
  function mulaiTimer() {
    berhentiTimer();
    var tick = function () {
      var el = document.getElementById('to-timer');
      var sisa = S.batas - Date.now();
      if (sisa <= 0) { berhentiTimer(); selesai(true); return; }
      if (el) {
        var m = Math.floor(sisa / 60000), d = Math.floor(sisa % 60000 / 1000);
        el.textContent = 'Sisa ' + m + ':' + (d < 10 ? '0' : '') + d;
        el.className = 'to-timer' + (sisa < 10 * 60000 ? ' low' : '');
      }
    };
    tick();
    timer = setInterval(tick, 1000);
  }
  function berhentiTimer() { if (timer) { clearInterval(timer); timer = null; } }

  /* ---------- hasil ---------- */
  function hitung() {
    var per = {};
    MODUL.forEach(function (m) { per[m.id] = { benar: 0, total: 0 }; });
    var benar = 0;
    S.soal.forEach(function (x) {
      var m = SOAL[x.i].m;
      per[m].total++;
      if (x.jawab === 0) { per[m].benar++; benar++; }
    });
    return { per: per, benar: benar, total: S.soal.length, nilai: Math.round(benar / S.soal.length * 100) };
  }

  function selesai(habis) {
    if (!S.selesai) {
      var kosong = S.soal.filter(function (x) { return x.jawab === null; }).length;
      if (!habis && kosong && !window.confirm(kosong + ' soal belum dijawab. Akhiri try out sekarang?')) return;
      S.selesai = true;
      S.habis = !!habis;
      S.akhir = Date.now();
      var r = hitung();
      var hist = riwayat();
      hist.push({ t: S.akhir, mode: S.mode === 'simulasi' ? 'Simulasi lengkap' : S.mode === 'modul' ? 'Modul ' + S.modul : 'Latihan cepat', benar: r.benar, total: r.total, nilai: r.nilai });
      try { localStorage.setItem(KEY + '-hasil', JSON.stringify(hist.slice(-20))); } catch (e) {}
      hapus();
      lacak('tryout_stra_selesai', { mode: S.mode, modul: S.modul || 0, nilai: r.nilai });
    }
    berhentiTimer();
    tampilHasil('salah');
  }

  function tampilHasil(filter) {
    var r = hitung();
    var menit = Math.max(1, Math.round((S.akhir - S.mulai) / 60000));
    var h = '<div class="to-score"><div class="to-big"><b>' + r.nilai + '</b><span>nilai dari 100</span></div><div><span class="to-no">' + esc(judulMode()) + '</span>' +
      '<p><b>' + r.benar + ' benar</b> dari ' + r.total + ' soal · waktu ' + menit + ' menit' + (S.habis ? ' (waktu habis)' : '') + '</p>' +
      '<p class="to-muted">Ambang latihan Octonaut ' + BATAS + ' persen per modul. Ambang ini hanya patokan belajar, bukan ketentuan kelulusan resmi Dewan Arsitek Indonesia.</p></div></div>';
    h += '<table class="to-tbl"><thead><tr><th>Modul</th><th>Benar</th><th>Persen</th><th>Status</th></tr></thead><tbody>';
    MODUL.forEach(function (m) {
      var p = r.per[m.id];
      if (!p.total) return;
      var pc = Math.round(p.benar / p.total * 100);
      h += '<tr><td>' + m.id + '. ' + esc(m.nama) + '</td><td>' + p.benar + '/' + p.total + '</td><td>' + pc + '%</td><td><span class="st ' + (pc >= BATAS ? 'ok">Siap' : 'kl">Perlu belajar lagi') + '</span></td></tr>';
    });
    h += '</tbody></table>';
    h += '<div class="to-row wrap"><button class="to-btn" data-act="ulang">Coba lagi mode ini</button><button class="to-btn ghost" data-act="keluar">Pilih mode lain</button></div>';
    h += '<h3 class="to-h">Pembahasan</h3><div class="to-row wrap"><button class="to-chipb' + (filter === 'semua' ? ' on' : '') + '" data-act="filter" data-f="semua">Semua soal</button><button class="to-chipb' + (filter === 'salah' ? ' on' : '') + '" data-act="filter" data-f="salah">Hanya yang salah atau kosong</button></div><ol class="to-rev">';
    S.soal.forEach(function (x, k) {
      var s = SOAL[x.i];
      var ok = x.jawab === 0;
      if (filter === 'salah' && ok) return;
      h += '<li class="' + (ok ? 'ok' : 'bad') + '" value="' + (k + 1) + '"><span class="to-no">Modul ' + s.m + '</span><p class="to-rq">' + esc(s.q) + '</p>' +
        '<p>Jawaban Anda: <b>' + (x.jawab === null ? 'tidak dijawab' : esc(s.o[x.jawab])) + '</b></p>' +
        (ok ? '' : '<p>Jawaban benar: <b>' + esc(s.o[0]) + '</b></p>') + '<p class="to-muted">' + esc(s.e) + '</p></li>';
    });
    h += '</ol>';
    root.innerHTML = h;
  }

  /* ---------- interaksi ---------- */
  root.addEventListener('click', function (ev) {
    var b = ev.target.closest('[data-act]');
    if (!b || b.disabled) return;
    var a = b.getAttribute('data-act');
    if (a === 'simulasi') buatSesi('simulasi');
    else if (a === 'cepat') buatSesi('cepat');
    else if (a === 'modul') buatSesi('modul', +b.getAttribute('data-m'));
    else if (a === 'lanjut') { S = muat(); if (S && S.batas && S.batas <= Date.now()) selesai(true); else tampilSoal(); }
    else if (a === 'buang') { hapus(); tampilAwal(); }
    else if (a === 'jawab') {
      var x = S.soal[S.pos];
      if (S.mode !== 'simulasi' && x.jawab !== null) return;
      x.jawab = +b.getAttribute('data-o');
      simpan();
      tampilSoal();
    }
    else if (a === 'prev') { S.pos = Math.max(0, S.pos - 1); simpan(); tampilSoal(); fokus(); }
    else if (a === 'next') { S.pos = Math.min(S.soal.length - 1, S.pos + 1); simpan(); tampilSoal(); fokus(); }
    else if (a === 'ke') { S.pos = +b.getAttribute('data-k'); simpan(); tampilSoal(); fokus(); }
    else if (a === 'ragu') { S.soal[S.pos].ragu = !S.soal[S.pos].ragu; simpan(); tampilSoal(); }
    else if (a === 'selesai') selesai(false);
    else if (a === 'keluar') { if (S && !S.selesai) simpan(); S = null; tampilAwal(); fokus(); }
    else if (a === 'ulang') { var md = S.mode, mm = S.modul; buatSesi(md, mm); fokus(); }
    else if (a === 'filter') tampilHasil(b.getAttribute('data-f'));
  });

  // papan ketik: 1-4 atau A-D untuk memilih, panah kiri/kanan untuk pindah soal
  document.addEventListener('keydown', function (ev) {
    if (!S || S.selesai || !root.querySelector('.to-q')) return;
    if (ev.target && /input|textarea|select/i.test(ev.target.tagName)) return;
    var r = root.getBoundingClientRect();
    if (r.bottom < 0 || r.top > window.innerHeight) return;
    var k = ev.key.toUpperCase();
    var n = '1234'.indexOf(k); if (n < 0) n = 'ABCD'.indexOf(k);
    if (n >= 0) { var btn = root.querySelectorAll('.to-opt')[n]; if (btn && !btn.disabled) btn.click(); }
    else if (ev.key === 'ArrowRight' && S.pos < S.soal.length - 1) { S.pos++; simpan(); tampilSoal(); }
    else if (ev.key === 'ArrowLeft' && S.pos > 0) { S.pos--; simpan(); tampilSoal(); }
  });

  function fokus() {
    var top = root.getBoundingClientRect().top;
    if (top < 0) root.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  tampilAwal();
})();
