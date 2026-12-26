/* คลังแนวข้อสอบ A-Level */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const app = $('app'), page = $('page'), side = $('side');
  let INDEX = null;
  const cache = {};
  let timerHandle = null, spy = null;

  // ---------- storage (ปลอดภัยเมื่อ localStorage ใช้ไม่ได้) ----------
  const mem = {};
  const store = {
    get(k, d) { try { const v = localStorage.getItem(k); return v == null ? (k in mem ? mem[k] : d) : JSON.parse(v); } catch { return k in mem ? mem[k] : d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { mem[k] = v; } },
    del(k) { delete mem[k]; try { localStorage.removeItem(k); } catch { /* ใช้ mem แทน */ } }
  };
  const keyOf = (cid, k) => `am1:${cid}:${k}`;
  const loadState = (cid, k) => store.get(keyOf(cid, k), { ans: {}, shown: {}, submitted: false, start: null, elapsed: 0 });
  const saveState = (cid, k, s) => store.set(keyOf(cid, k), s);
  const bestOf = (cid, k) => store.get(`am1:best:${cid}:${k}`, null);
  let mode = store.get('am1:mode', 'practice'); // practice | exam

  // ---------- rich text + KaTeX ----------
  function splitMath(s) {
    const out = []; let buf = ''; let i = 0; const n = s.length;
    while (i < n) {
      if (s[i] === '\\' && s[i + 1] === '$') { buf += '$'; i += 2; continue; }
      if (s.startsWith('$$', i)) {
        const j = s.indexOf('$$', i + 2); if (j < 0) { buf += s.slice(i); break; }
        out.push(['t', buf]); buf = ''; out.push(['d', s.slice(i + 2, j)]); i = j + 2; continue;
      }
      if (s[i] === '$') {
        let j = i + 1; while (j < n && !(s[j] === '$' && s[j - 1] !== '\\')) j++;
        if (j >= n) { buf += s.slice(i); break; }
        out.push(['t', buf]); buf = ''; out.push(['i', s.slice(i + 1, j)]); i = j + 1; continue;
      }
      buf += s[i]; i++;
    }
    out.push(['t', buf]);
    return out;
  }
  function tex(t, display) {
    try { return window.katex.renderToString(t, { displayMode: display, throwOnError: false, strict: false }); }
    catch (e) { return `<code>${t.replace(/</g, '&lt;')}</code>`; }
  }
  function rich(s) {
    s = String(s).replace(/>\s*\n\s*</g, '><').trim();
    const html = splitMath(s).map(([k, v]) => {
      if (k === 'i') return tex(v, false);
      if (k === 'd') return tex(v, true);
      return v.replace(/\n[ \t]*\n+/g, '\u0000').replace(/\n/g, '<br>').replace(/\u0000/g, '</div><div class="para">');
    }).join('');
    return `<div class="para">${html}</div>`;
  }

  // ---------- helpers ----------
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const fmtNum = x => Number(x).toFixed(2).replace(/\.00$/, '');
  const isTF = q => Array.isArray(q.st);
  const full3 = a => Array.isArray(a) && a.length === 3 && a.every(x => x === true || x === false);
  const done = (q, a) => isTF(q) ? full3(a) : a != null && a !== '';
  const tfHits = (q, a) => Array.isArray(a) ? q.a.filter((x, i) => a[i] === x).length : 0;
  // ปรนัยข้อละ 3, ตอนที่ 2 ข้อละ 5 (เลือกตอบเชิงซ้อน: ถูก 3 ข้อย่อยได้เต็ม ถูก 2 ได้ครึ่ง)
  const score = (q, a) => isTF(q) ? (done(q, a) ? [0, 0, 2.5, 5][tfHits(q, a)] : 0) : (isRight(q, a) ? (q.c ? 3 : 5) : 0);
  const ansText = q => isTF(q) ? q.a.map((x, i) => `${i + 1}. ${x ? 'ใช่' : 'ไม่ใช่'}`).join('  ') : q.c ? `ข้อ ${q.a}` : fmtNum(q.a);
  const isRight = (q, a) => {
    if (a == null || a === '') return false;
    if (isTF(q)) return done(q, a) && tfHits(q, a) === 3;
    if (q.c) return Number(a) === q.a;
    const x = parseFloat(String(a).replace(/,/g, ''));
    return Number.isFinite(x) && Math.abs(x - q.a) < 0.0051;
  };
  const chOf = cid => INDEX.chapters.find(c => c.id === cid);
  const subOf = id => INDEX.subjects.find(s => s.id === id);
  const chapterNo = cid => parseInt(cid.match(/\d+/)[0], 10);
  const short = t => t.replace(/\s*\(.*\)/, '');
  async function getJSON(url) { const r = await fetch(url, { cache: 'no-cache' }); if (!r.ok) throw new Error(r.status); return r.json(); }
  async function chapter(cid) { return cache[cid] || (cache[cid] = await getJSON(`data/${cid}.json`)); }
  const fmtTime = sec => { sec = Math.max(0, Math.floor(sec)); return `${String(Math.floor(sec / 60)).padStart(2, '0')}:${String(sec % 60).padStart(2, '0')}`; };
  const say = t => { $('live').textContent = ''; setTimeout(() => { $('live').textContent = t; }, 30); };
  const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ไอคอนจาก Lucide (ISC License)
  const P = {
    math1: '<path d="M18 7V5a1 1 0 0 0-1-1H6.5a.5.5 0 0 0-.4.8l4.5 6a2 2 0 0 1 0 2.4l-4.5 6a.5.5 0 0 0 .4.8H17a1 1 0 0 0 1-1v-2"/>',
    phy: '<circle cx="12" cy="12" r="1"/><path d="M20.2 20.2c2.04-2.03.02-7.36-4.5-11.9-4.54-4.52-9.87-6.54-11.9-4.5-2.04 2.03-.02 7.36 4.5 11.9 4.54 4.52 9.87 6.54 11.9 4.5"/><path d="M15.7 15.7c4.52-4.54 6.54-9.87 4.5-11.9-2.03-2.04-7.36-.02-11.9 4.5-4.52 4.54-6.54 9.87-4.5 11.9 2.03 2.04 7.36.02 11.9-4.5"/>',
    chem: '<path d="M14 2v6a2 2 0 0 0 .245.96l5.51 10.08A2 2 0 0 1 18 22H6a2 2 0 0 1-1.755-2.96l5.51-10.08A2 2 0 0 0 10 8V2"/><path d="M6.453 15h11.094"/><path d="M8.5 2h7"/>',
    bio: '<path d="M11 20a10 10 0 0 0 10-10 25.9 25.9 0 0 0-1.04-7.281 1 1 0 0 0-1.755-.325C15.833 5.5 13 5.5 9.8 6.1A7 7 0 0 0 11 20"/><path d="M2 21a5 5 0 0 1 2.911-4.544C7.613 15.212 8.351 15.24 11 13"/>',
    search: '<path d="m21 21-4.34-4.34"/><circle cx="11" cy="11" r="8"/>',
    menu: '<path d="M4 5h16"/><path d="M4 12h16"/><path d="M4 19h16"/>',
    right: '<path d="m9 18 6-6-6-6"/>', x: '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>', check: '<path d="M20 6 9 17l-5-5"/>',
    clock: '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    list: '<path d="M3 5h.01"/><path d="M3 12h.01"/><path d="M3 19h.01"/><path d="M8 5h13"/><path d="M8 12h13"/><path d="M8 19h13"/>',
    ext: '<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>'
  };
  const icon = n => `<svg class="i" viewBox="0 0 24 24" aria-hidden="true">${P[n] || ''}</svg>`;
  const TINT = { math1: 'orange', phy: 'blue', chem: 'purple', bio: 'green' };
  const TAGS = ['blue', 'orange', 'purple', 'green', 'pink'];
  const strandTag = (subj, strand) => {
    const all = [...new Set(INDEX.chapters.filter(c => c.subj === subj).map(c => c.strand))];
    return `<span class="tag c-${TAGS[all.indexOf(strand) % TAGS.length]}">${esc(strand)}</span>`;
  };

  // สถานะของแต่ละชุด อ่านจากคำตอบที่บันทึกในเครื่อง
  function status(cid, k) {
    const st = store.get(keyOf(cid, k), null), best = bestOf(cid, k);
    const n = st && st.ans ? Object.values(st.ans).filter(a => Array.isArray(a) ? full3(a) : a != null && a !== '').length : 0;
    return { n, best, open: n > 0 && !st.submitted };
  }

  // ---------- ภาพหัวหน้าวิชา: เส้นจากเนื้อหาของวิชานั้นเอง ----------
  function cover(subj) {
    const W = 1200, H = 200, f = x => x.toFixed(1); let g = '';
    if (subj === 'math1') { // ผลบวกย่อยของอนุกรมฟูเรียร์ของคลื่นสี่เหลี่ยม
      for (let m = 1; m <= 6; m++) {
        let d = '';
        for (let x = 0; x <= W; x += 4) { let y = 0; for (let j = 0; j < m; j++) y += Math.sin((2 * j + 1) * (x / W) * Math.PI * 5) / (2 * j + 1); d += `${x ? 'L' : 'M'}${x} ${f(100 - y * 72)}`; }
        g += `<path d="${d}" opacity="${f(.15 + m * .1)}"/>`;
      }
    } else if (subj === 'phy') { // คลื่นจากแหล่งกำเนิดสองจุดแทรกสอดกัน
      for (const cx of [480, 720]) for (let r = 22; r < 900; r += 22) g += `<circle cx="${cx}" cy="100" r="${r}" opacity="${f(Math.max(.12, .75 - r / 900))}"/>`;
    } else if (subj === 'chem') { // โครงผลึกแกรฟีน พร้อมพันธะคู่สลับ
      const s = 30, w = s * Math.sqrt(3);
      for (let r = -1; r < 6; r++) for (let c = -1; c < W / w + 1; c++) {
        const x = c * w + (r % 2 ? w / 2 : 0), y = r * s * 1.5;
        const p = [0, 1, 2, 3].map(i => { const a = Math.PI / 180 * (60 * i - 90); return [x + s * Math.cos(a), y + s * Math.sin(a)]; });
        g += `<path d="M${p.map(q => q.map(f).join(' ')).join('L')}" opacity=".5"/>`;
        const [a, b] = [p[1], p[2]]; g += `<path d="M${f(a[0] - 6)} ${f(a[1] + 4)}L${f(b[0] - 6)} ${f(b[1] - 4)}" opacity=".5"/>`;
      }
    } else { // การเรียงเมล็ดทานตะวัน มุมทอง 137.5 องศา
      for (let i = 1; i < 1500; i++) { const r = 15.5 * Math.sqrt(i), a = i * 2.39996, x = 600 + r * Math.cos(a), y = 100 + r * Math.sin(a); if (y > -8 && y < 208) g += `<circle cx="${f(x)}" cy="${f(y)}" r="${f(1.6 + Math.min(3.2, r / 130))}" opacity=".55"/>`; }
    }
    return `<div class="cover cv-${TINT[subj]}" aria-hidden="true"><svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid slice" ${subj === 'bio' ? 'fill="currentColor"' : 'fill="none" stroke="currentColor" stroke-width="1.4"'}>${g}</svg></div>`;
  }

  // ---------- แถบข้าง ----------
  const opened = new Set();
  let here = { subj: null, cid: null };
  function renderSide() {
    const { subj, cid } = here, tree = $('tree'), y = tree.scrollTop;
    tree.innerHTML = INDEX.subjects.map(s => {
      const chs = INDEX.chapters.filter(c => c.subj === s.id); if (!chs.length) return '';
      const on = opened.has(s.id);
      return `<div class="sub-row ${s.id === subj && !cid ? 'on' : ''}"><button data-tree="${s.id}" aria-expanded="${on}" aria-label="บทในวิชา${esc(s.name)}">${icon('right')}</button>
        <a href="#/${s.id}" ${s.id === subj && !cid ? 'aria-current="page"' : ''}>${icon(s.id)}${esc(s.name)}</a></div>` +
        (on ? `<ul class="leaves">${chs.map(c => `<li><a class="leaf ${c.id === cid ? 'on' : ''}" ${c.id === cid ? 'aria-current="page"' : ''} href="#/${c.id}" title="${esc(c.title)}"><span class="no">${chapterNo(c.id)}</span><span class="nm">${esc(short(c.title))}</span></a></li>`).join('')}</ul>` : '');
    }).join('');
    tree.scrollTop = y;
    tree.querySelectorAll('[data-tree]').forEach(b => b.onclick = () => {
      const id = b.dataset.tree; opened.has(id) ? opened.delete(id) : opened.add(id);
      renderSide(); tree.querySelector(`[data-tree="${id}"]`).focus();
    });
  }
  function place(subj, cid, crumbs, title) {
    if (here.subj !== subj) { opened.clear(); opened.add(subj); }
    here = { subj, cid }; store.set('am1:subj', subj);
    renderSide();
    const on = $('tree').querySelector('.leaf.on');
    if (on) { const t = $('tree'), r = on.getBoundingClientRect(), b = t.getBoundingClientRect(); if (r.top < b.top || r.bottom > b.bottom) t.scrollTop += r.top - b.top - b.height / 2; }
    $('crumbs').innerHTML = crumbs.map((c, i) => i < crumbs.length - 1 ? `<a href="${c[1]}">${esc(c[0])}</a><span class="sep" aria-hidden="true">/</span>` : `<span class="cur" aria-current="page">${esc(c[0])}</span>`).join('');
    document.title = `${title} | คลังแนวข้อสอบ A-Level`;
  }
  const narrow = () => matchMedia('(max-width:860px)').matches;
  function drawer(open, back = true) {
    if (open === side.classList.contains('open')) return;
    side.classList.toggle('open', open); page.inert = open;
    $('sideOpen').setAttribute('aria-expanded', open);
    document.body.style.overflow = open ? 'hidden' : '';
    if (open) $('sideClose').focus(); else if (back) $('sideOpen').focus();
  }

  // ---------- หน้าวิชา ----------
  const unfolded = new Set();
  function renderHome(subj) {
    const S = subOf(subj), chs = INDEX.chapters.filter(c => c.subj === subj);
    place(subj, null, [[S.name]], S.name);
    page.classList.remove('has-dock');
    const total = chs.reduce((t, c) => t + c.count, 0), bio = subj === 'bio';
    const lv = S.levels || [];
    let nSets = 0, nSent = 0; const pending = [];
    chs.forEach(c => c.sets.forEach(k => { const s = status(c.id, k); nSets++; if (s.best != null) nSent++; if (s.open && s.n < 30) pending.push({ c, k, n: s.n }); }));
    const recent = store.get('am1:recent', []);
    const rank = p => { const i = recent.indexOf(`${p.c.id}/${p.k}`); return i < 0 ? 999 : i; };
    pending.sort((a, b) => rank(a) - rank(b));

    // มือถือ: กดชื่อบทแล้วกางชุด 1–4 ออกมา / จอใหญ่: ชุด 1–4 เป็นช่องอยู่ท้ายแถว
    const fold = narrow();
    const cell = (c, k) => {
      if (!c.sets.includes(k)) return '<span class="cell none"></span>';
      const s = status(c.id, k); let cls = '', body = 'เริ่มทำ', say = 'ยังไม่ได้ทำ';
      if (s.open && s.n < 30) { cls = 'going'; body = `${s.n}/30`; say = `ทำค้างไว้ ${s.n} จาก 30 ข้อ`; }
      else if (s.best != null) { cls = 'done'; body = `${s.best}<i> คะแนน</i>`; say = `คะแนนดีสุด ${s.best} จาก 100`; }
      else if (s.n >= 30) { cls = 'done'; body = 'ครบ 30'; say = 'ทำครบ 30 ข้อ'; }
      return `<a class="cell ${cls}" href="#/${c.id}/${k}" aria-label="${esc(c.title)} ชุด ${k} ${esc(lv[k - 1] || '')} ${say}"><b>ชุด ${k}</b><span class="lv">${esc(lv[k - 1] || '')}</span><span class="r">${body}</span></a>`;
    };
    const row = c => {
      const ss = c.sets.map(k => status(c.id, k)), going = ss.some(s => s.open && s.n < 30), n = ss.filter(s => s.best != null || s.n >= 30).length;
      const sum = going ? '<span class="tag c-blue">ทำค้างไว้</span>' : n ? `<span class="tag c-green">เสร็จ ${n}/${c.sets.length}</span>` : '';
      const on = unfolded.has(c.id);
      return `<li class="ch ${on ? 'open' : ''}"><a class="name" href="#/${c.id}" ${fold ? `role="button" data-fold="${c.id}" aria-expanded="${on}"` : ''}><span class="no">${chapterNo(c.id)}</span><span class="t">${esc(c.title)}</span>${sum}${icon('right')}</a><div class="sets">${[1, 2, 3, 4].map(k => cell(c, k)).join('')}</div></li>`;
    };
    const groups = {}; chs.forEach(c => (groups[c.strand] = groups[c.strand] || []).push(c));
    const list = Object.entries(groups).map(([g, l]) => `<h3 class="gh">${strandTag(subj, g)}</h3><ul class="db">${l.map(row).join('')}</ul>`).join('');

    app.innerHTML = `${cover(subj)}<div class="home">
      <div class="pic cv-${TINT[subj]}">${icon(subj)}</div>
      <h1>${esc(S.full)}</h1>
      <p class="lead">เลือกบท แล้วกดชุดที่อยากทำ ทุกข้อมีเฉลยละเอียด</p>
      <dl class="props">
        <dt>ข้อสอบ</dt><dd>${chs.length} บท ${total.toLocaleString()} ข้อ</dd>
        <dt>ใน 1 ชุด</dt><dd>30 ข้อ 100 คะแนน เทียบเวลาจริง 90 นาที</dd>
        <dt>ส่งแล้ว</dt><dd>${nSent} จาก ${nSets} ชุด<span class="meter" aria-hidden="true"><i style="width:${nSent / nSets * 100}%"></i></span></dd>
      </dl>
      ${pending.length ? `<section class="resume"><h2 class="sec">ทำต่อจากที่ค้างไว้</h2>${pending.slice(0, 3).map(p => `<a href="#/${p.c.id}/${p.k}">${icon(subj)}<span class="nm">${esc(short(p.c.title))}</span><span class="st">ชุด ${p.k}</span><span class="tag c-blue num">${p.n}/30</span></a>`).join('')}</section>` : ''}
      <h2 class="sec">ทุกบท</h2>
      <div class="heads" aria-hidden="true"><span></span>${[1, 2, 3, 4].map(k => `<span><b>ชุด ${k}</b>${esc(lv[k - 1] || '')}</span>`).join('')}</div>
      ${list}
      <section class="help"><h2 class="sec">วิธีใช้</h2>
        ${[['ฝึกทีละข้อกับจำลองสอบต่างกันอย่างไร', '<b>ฝึกทีละข้อ</b> เลือกคำตอบแล้วรู้ผลทันที เปิดเฉลยอ่านได้ทุกข้อ<br><b>จำลองสอบ</b> จับเวลาเทียบ 90 นาที ทำเสร็จแล้วกดส่งคำตอบจึงเห็นคะแนนและเฉลย'],
           ['คิดคะแนนอย่างไร', `ปรนัย 25 ข้อ ข้อละ 3 คะแนน และตอนที่ 2 อีก 5 ข้อ ข้อละ 5 คะแนน รวม 100 คะแนน<br>${bio ? 'ตอนที่ 2 เป็นข้อเลือกใช่หรือไม่ใช่ ถูก 3 ข้อย่อยได้เต็ม ถูก 2 ได้ครึ่ง นอกนั้นไม่ได้คะแนน เหมือนเกณฑ์สนามจริง' : 'ตอนที่ 2 ตอบเป็นตัวเลข ทศนิยมไม่เกิน 2 ตำแหน่ง'}`],
           ['คำตอบที่ทำไว้หายไหม', 'คำตอบบันทึกในเบราว์เซอร์ของเครื่องนี้อัตโนมัติ เปิดจากเครื่องอื่นหรือล้างข้อมูลเบราว์เซอร์จะไม่เห็นคำตอบเดิม'],
           ['หาข้อสอบจริงได้ที่ไหน', 'ข้อสอบจริงย้อนหลังพร้อมเฉลยดาวน์โหลดได้ที่ <a href="https://mytcas.com/answers" target="_blank" rel="noopener">mytcas.com/answers</a>']]
          .map(([q, a]) => `<details><summary>${icon('right')}${q}</summary><p>${a}</p></details>`).join('')}
      </section></div>`;
    app.querySelectorAll('[data-fold]').forEach(b => {
      b.onclick = ev => { ev.preventDefault(); ev.stopPropagation(); const id = b.dataset.fold, on = !unfolded.has(id); on ? unfolded.add(id) : unfolded.delete(id); b.parentElement.classList.toggle('open', on); b.setAttribute('aria-expanded', on); };
      b.onkeydown = ev => { if (ev.key === ' ') { ev.preventDefault(); b.click(); } };
    });
  }

  // ---------- หน้าชุดข้อสอบ ----------
  async function renderChapter(cid, k, token) {
    const meta = chOf(cid), S = subOf(meta.subj);
    const crumbs = [[S.name, `#/${S.id}`], [short(meta.title)]];
    place(meta.subj, cid, crumbs, short(meta.title));
    let ch = cache[cid];
    if (!ch) {
      app.innerHTML = '<div class="loading">กำลังโหลดข้อสอบ…</div>';
      try { ch = await chapter(cid); } catch {
        if (token !== routeNo) return;
        app.innerHTML = '<div class="empty"><p>โหลดบทนี้ไม่สำเร็จ ตรวจอินเทอร์เน็ตแล้วลองอีกครั้ง</p><button class="btn" id="retry">โหลดบทนี้ใหม่</button></div>';
        $('retry').onclick = route; return;
      }
      if (token !== routeNo) return;
    }
    if (!ch.sets.length) { app.innerHTML = '<div class="empty">บทนี้กำลังเพิ่มข้อสอบ</div>'; return; }
    if (!k) k = store.get(`am1:last:${cid}`, ch.sets[0].k);
    const set = ch.sets.find(s => s.k === k) || ch.sets[0];
    store.set(`am1:last:${cid}`, set.k);
    const lvs = set.qs.map(q => q.lv), lo = Math.min(...lvs), hi = Math.max(...lvs);
    app.innerHTML = `<div class="exam">
      <header class="ex-head"><h1>${esc(ch.title)}</h1>
        <div class="ex-sub">${strandTag(meta.subj, ch.strand)}<span>บทที่ ${chapterNo(cid)}</span><span>ความยาก ${lo === hi ? lo : `${lo}–${hi}`} จาก 5</span></div>
        <nav class="views" aria-label="ชุดข้อสอบ">${ch.sets.map(s => { const [a, b] = s.name.split(' · '); return `<a class="view ${s.k === set.k ? 'on' : ''}" ${s.k === set.k ? 'aria-current="page"' : ''} href="#/${cid}/${s.k}"><b>${esc(a)}</b>${esc(b || '')}</a>`; }).join('')}</nav>
        <div class="tools" id="tools"></div></header>
      <div class="qs" id="exam"></div>
      <aside class="rail" data-nav aria-label="เลือกข้อ"></aside></div>
      <div class="dock" id="dock"></div>`;
    page.classList.add('has-dock');
    const v = app.querySelector('.view.on'), vs = v.parentElement; vs.scrollLeft = v.offsetLeft - vs.offsetLeft - 130;
    renderSet(cid, set);
  }

  function renderSet(cid, set) {
    const host = $('exam');
    let st = loadState(cid, set.k);
    const save = () => saveState(cid, set.k, st);
    // ถ้าชุดนี้ถูกปรับลำดับตัวเลือกหลังทำไปแล้ว ล้างคำตอบเก่า (คะแนนดีสุดยังอยู่)
    if (st.v !== set.v) { if (Object.keys(st.ans).length && (st.v !== undefined || set.rs)) { st.ans = {}; st.shown = {}; st.submitted = false; st.start = null; } st.v = set.v; save(); }
    if (mode === 'exam' && !st.submitted && st.start == null) { st.start = Date.now(); save(); }
    const byN = {}; set.qs.forEach(q => { byN[q.n] = q; });
    const answered = () => set.qs.filter(q => done(q, st.ans[q.n])).length;
    const nextOpen = () => set.qs.find(q => q.n > cur && !done(q, st.ans[q.n])) || set.qs.find(q => !done(q, st.ans[q.n]));
    let cur = 1;
    const revealed = q => st.submitted || (mode === 'practice' && done(q, st.ans[q.n]));
    const part1 = set.qs.filter(q => q.c), part2 = set.qs.filter(q => !q.c);

    // --- โจทย์ 1 ข้อ ---
    const qHtml = q => {
      const a = st.ans[q.n], has = done(q, a), reveal = revealed(q), right = isRight(q, a);
      let body;
      if (q.c) {
        body = `<div class="choices" role="group" aria-label="ตัวเลือกข้อ ${q.n}">` + q.c.map((c, i) => {
          const idx = i + 1, mine = Number(a) === idx; let cls = '', mark = idx, note = '';
          if (reveal) { if (idx === q.a) { cls = 'correct'; mark = icon('check'); note = ' คำตอบที่ถูก'; } else if (mine) { cls = 'incorrect'; mark = icon('x'); note = ' ที่คุณเลือก ยังไม่ถูก'; } }
          else if (mine) cls = 'sel';
          return `<button class="choice ${cls}" data-c="${idx}" aria-pressed="${mine}" ${reveal ? 'disabled' : ''}><span class="cn">${mark}${note ? `<span class="sr">${idx}${note}</span>` : ''}</span><span>${rich(c)}</span></button>`;
        }).join('') + '</div>';
      } else if (isTF(q)) {
        const A = Array.isArray(a) ? a : [];
        body = '<div class="tf">' + q.st.map((t, i) => {
          const btn = (val, lab) => {
            let c2 = A[i] === val ? 'sel' : '';
            if (reveal) c2 = q.a[i] === val ? 'correct' : (A[i] === val ? 'incorrect' : '');
            return `<button class="tfb ${c2}" data-i="${i}" data-v="${val ? 1 : 0}" aria-pressed="${A[i] === val}" ${reveal ? 'disabled' : ''}>${lab}</button>`;
          };
          return `<div class="tfrow"><div class="tft"><b>${i + 1}.</b><div>${rich(t)}</div></div><div class="tfbs" role="group" aria-label="ข้อความที่ ${i + 1}">${btn(true, 'ใช่')}${btn(false, 'ไม่ใช่')}</div></div>`;
        }).join('') + '</div>';
      } else {
        body = `<div class="fill"><input inputmode="decimal" autocomplete="off" aria-label="คำตอบข้อ ${q.n}" placeholder="ตอบเป็นตัวเลข" value="${a == null ? '' : esc(a)}" ${reveal ? 'disabled' : ''}>${!reveal && mode === 'practice' ? '<button class="btn" data-check>ตรวจคำตอบ</button>' : ''}</div>`;
      }
      let verdict = '';
      if (reveal) verdict = !has ? '<span class="verdict no">ไม่ได้ตอบ</span>' : right ? '<span class="verdict ok">ถูกต้อง</span>'
        : isTF(q) ? `<span class="verdict no">ถูก ${tfHits(q, a)} จาก 3 ข้อย่อย ได้ ${score(q, a)} คะแนน</span>` : `<span class="verdict no">ยังไม่ถูก</span>`;
      const canShow = mode === 'practice' || st.submitted, shown = canShow && !!st.shown[q.n];
      return `<article class="q ${reveal && has ? (right ? 'right' : 'wrong') : ''}" id="q${q.n}" data-q="${q.n}">
        <h3 class="qn"><span class="sr">ข้อ </span>${q.n}</h3>
        <div class="qb"><div class="qmeta"><span class="tag">${esc(q.tp)}</span><span>ความยาก ${q.lv}/5</span></div>
        <div class="qtext">${rich(q.q)}</div>${body}
        ${canShow || verdict ? `<div class="qfoot">${canShow ? `<button class="toggle" data-sol aria-expanded="${shown}">${icon('right')}เฉลย</button>` : ''}${verdict}</div>` : ''}
        ${shown ? `<div class="sol"><div class="key">ตอบ ${ansText(q)}</div>${rich(q.s.replace(/\n\s*ตอบ[^\n]*$/, ''))}</div>` : ''}</div></article>`;
    };

    // --- เครื่องมือ ตารางเลขข้อ และแถบล่าง ---
    const navBtn = q => {
      const a = st.ans[q.n], has = done(q, a), rv = revealed(q);
      const cls = rv ? (isRight(q, a) ? 'r' : 'w') : has ? 'd' : '', t = rv ? (isRight(q, a) ? 'ถูก' : 'ยังไม่ถูก') : has ? 'ตอบแล้ว' : 'ยังไม่ได้ทำ';
      return `<button data-jump="${q.n}" class="${cls}${q.n === cur ? ' cur' : ''}" ${q.n === cur ? 'aria-current="true"' : ''} aria-label="ข้อ ${q.n} ${t}">${q.n}</button>`;
    };
    const clockHtml = () => mode === 'exam' ? `<span class="timer num">${icon('clock')}<span data-timer></span></span>` : '';
    const goBtn = c => { const n = !st.submitted && nextOpen(); return n ? `<button class="btn ${c}" data-next>ไปข้อที่ยังไม่ทำ</button>` : ''; };
    const sendBtn = () => mode === 'exam' && !st.submitted ? '<button class="btn primary" data-submit>ส่งคำตอบ</button>' : '';
    function paintNav() {
      const n = answered();
      document.querySelectorAll('[data-nav]').forEach(el => {
        el.innerHTML = `<div class="nav-n"><b class="num">ทำแล้ว ${n}/30</b>${clockHtml()}</div><span class="meter"><i style="width:${n / 30 * 100}%"></i></span>
          <p class="nav-p">ตอนที่ 1</p><div class="nav-g">${part1.map(navBtn).join('')}</div>
          <p class="nav-p">ตอนที่ 2</p><div class="nav-g">${part2.map(navBtn).join('')}</div>
          <div class="nav-a">${sendBtn()}${goBtn('')}</div>`;
      });
      $('dock').innerHTML = `<button class="btn" data-sheet aria-haspopup="dialog">${icon('list')}<span class="num">${n}/30 ข้อ</span></button>${clockHtml()}${sendBtn() || goBtn('go')}`;
      paintTime();
    }
    function paintTime() {
      if (mode !== 'exam') return;
      const sec = st.submitted ? st.elapsed : (Date.now() - st.start) / 1000;
      document.querySelectorAll('[data-timer]').forEach(e => {
        e.innerHTML = `${fmtTime(sec)}<span class="of"> / 90:00</span>`; e.parentElement.classList.toggle('over', !st.submitted && sec > 5400);
      });
    }
    function paintTools() {
      const b = bestOf(cid, set.k);
      $('tools').innerHTML = `<div class="seg" role="group" aria-label="โหมด"><button data-mode="practice" aria-pressed="${mode === 'practice'}" class="${mode === 'practice' ? 'on' : ''}">ฝึกทีละข้อ</button><button data-mode="exam" aria-pressed="${mode === 'exam'}" class="${mode === 'exam' ? 'on' : ''}">จำลองสอบ</button></div>
        <button class="btn quiet" id="reset">ล้างคำตอบ</button>
        <p class="mode-note">${st.submitted ? 'ส่งแล้ว ดูเฉลยได้ทุกข้อ กดล้างคำตอบเพื่อทำใหม่' : mode === 'exam' ? 'เห็นคะแนนและเฉลยหลังกดส่งคำตอบ' : 'เลือกคำตอบแล้วรู้ผลทันที'}${b != null ? ` คะแนนดีสุด ${b}/100` : ''}</p>`;
      $('tools').querySelectorAll('[data-mode]').forEach(x => x.onclick = () => {
        mode = x.dataset.mode; store.set('am1:mode', mode); const y = scrollY; renderSet(cid, set); scrollTo(0, y);
        $('tools').querySelector(`[data-mode="${mode}"]`).focus({ preventScroll: true });
      });
      $('reset').onclick = e => {
        if (!armed(e.currentTarget, 'กดอีกครั้งเพื่อล้าง')) return;
        store.del(keyOf(cid, set.k)); renderSet(cid, set); scrollTo(0, 0); $('reset').focus({ preventScroll: true }); say('ล้างคำตอบแล้ว');
      };
    }

    // --- เปลี่ยนเฉพาะข้อที่กด ไม่วาดทั้งหน้าใหม่ ---
    function repaint(n, focusSel) {
      const old = $('q' + n), had = old.contains(document.activeElement);
      const box = document.createElement('div'); box.innerHTML = qHtml(byN[n]); const neu = box.firstElementChild;
      old.replaceWith(neu); if (spy) { spy.unobserve(old); spy.observe(neu); }
      if (had) (neu.querySelector(focusSel) || neu.querySelector('[data-sol]'))?.focus({ preventScroll: true });
      paintNav();
    }
    function answer(n, v, focusSel) {
      st.ans[n] = v; save(); remember(cid, set.k); repaint(n, focusSel);
      const q = byN[n]; if (mode === 'practice' && done(q, v)) say(isRight(q, v) ? `ข้อ ${n} ถูกต้อง` : `ข้อ ${n} ยังไม่ถูก`);
    }
    const jump = n => {
      if ($('sheet').open) $('sheet').close();
      const el = $('q' + n), far = Math.abs(el.getBoundingClientRect().top) > innerHeight * 1.5; // ไกลมากให้กระโดดเลย ไม่ต้องรอเลื่อน
      el.scrollIntoView({ behavior: far || calm() ? 'auto' : 'smooth', block: 'start' });
      el.tabIndex = -1; el.style.outline = 'none'; el.focus({ preventScroll: true });
    };
    function submit(btn) {
      const left = 30 - answered();
      if (left > 0 && !armed(btn, `เหลือ ${left} ข้อ กดส่งอีกครั้ง`)) return;
      if ($('sheet').open) $('sheet').close();
      st.submitted = true; st.elapsed = (Date.now() - (st.start || Date.now())) / 1000;
      st.score = set.qs.reduce((s, q) => s + score(q, st.ans[q.n]), 0); save();
      const b = bestOf(cid, set.k); if (b == null || st.score > b) store.set(`am1:best:${cid}:${set.k}`, st.score);
      renderSet(cid, set);
      const r = $('result'); r.focus({ preventScroll: true }); r.scrollIntoView({ block: 'start' });
    }

    host.innerHTML = (st.submitted ? resultHtml(set, st) : '') +
      `<h2 class="part">ตอนที่ 1 ปรนัย 5 ตัวเลือก<small>${part1.length} ข้อ ข้อละ 3 คะแนน</small></h2>` + part1.map(qHtml).join('') +
      `<h2 class="part">ตอนที่ 2 ${part2.some(isTF) ? 'เลือกใช่หรือไม่ใช่' : 'เติมคำตอบเป็นตัวเลข'}<small>${part2.length} ข้อ ข้อละ 5 คะแนน</small></h2>` + part2.map(qHtml).join('');
    paintTools(); paintNav();

    host.onclick = e => {
      const t = e.target.closest('button'), art = e.target.closest('.q'); if (!t || !art || t.disabled) return;
      const n = Number(art.dataset.q);
      if (t.dataset.c) answer(n, Number(t.dataset.c), `[data-c="${t.dataset.c}"]:not([disabled])`);
      else if (t.dataset.i) {
        const a = Array.isArray(st.ans[n]) ? st.ans[n].slice() : [null, null, null]; a[Number(t.dataset.i)] = t.dataset.v === '1';
        answer(n, a, `[data-i="${t.dataset.i}"][data-v="${t.dataset.v}"]:not([disabled])`);
      } else if ('check' in t.dataset) { const v = art.querySelector('input').value.trim(); if (v !== '') answer(n, v); else art.querySelector('input').focus(); }
      else if ('sol' in t.dataset) { st.shown[n] = !st.shown[n]; save(); repaint(n, '[data-sol]'); }
    };
    host.onkeydown = e => { if (e.key === 'Enter' && e.target.matches('.fill input')) { const b = e.target.parentElement.querySelector('[data-check]'); if (b) b.click(); else e.target.blur(); } };
    // โหมดสอบ: บันทึกทันทีที่พิมพ์ จะได้ไม่หายถ้ากดส่งหรือปิดหน้าเลย
    host.oninput = e => { if (mode === 'exam' && e.target.matches('.fill input')) { st.ans[e.target.closest('.q').dataset.q] = e.target.value.trim(); save(); remember(cid, set.k); paintNav(); } };

    actions = e => {
      const t = e.target.closest('button'); if (!t) return;
      if (t.dataset.jump) jump(Number(t.dataset.jump));
      else if ('next' in t.dataset) { const q = nextOpen(); if (q) jump(q.n); }
      else if ('submit' in t.dataset) submit(t);
      else if ('sheet' in t.dataset) $('sheet').showModal();
    };
    app.querySelector('.rail').onclick = $('sheet').querySelector('[data-nav]').onclick = $('dock').onclick = e => actions(e);

    clearInterval(timerHandle);
    if (mode === 'exam' && !st.submitted) timerHandle = setInterval(paintTime, 1000);

    // ไฮไลต์เลขข้อที่กำลังอ่าน
    if (spy) spy.disconnect();
    const seen = new Set();
    spy = new IntersectionObserver(es => {
      es.forEach(x => { const n = Number(x.target.dataset.q); x.isIntersecting ? seen.add(n) : seen.delete(n); });
      const n = seen.size ? Math.min(...seen) : cur; if (n === cur) return; cur = n;
      document.querySelectorAll('[data-jump]').forEach(b => { const on = Number(b.dataset.jump) === cur; b.classList.toggle('cur', on); on ? b.setAttribute('aria-current', 'true') : b.removeAttribute('aria-current'); });
    }, { rootMargin: '-64px 0px -55% 0px' });
    host.querySelectorAll('.q').forEach(q => spy.observe(q));
  }
  let actions = () => {};

  function resultHtml(set, st) {
    let mc = 0, p2 = 0, nr = 0; const miss = [];
    set.qs.forEach(q => { const a = st.ans[q.n]; if (isRight(q, a)) nr++; else miss.push(q.n); if (q.c) mc += score(q, a); else p2 += score(q, a); });
    return `<section class="result" id="result" tabindex="-1" aria-label="ผลสอบ"><div class="big num">${mc + p2} <small>จาก 100 คะแนน</small></div>
      <dl class="num"><dt>ถูก</dt><dd>${nr} จาก 30 ข้อ</dd><dt>ตอนที่ 1</dt><dd>${mc} จาก 75 คะแนน</dd><dt>ตอนที่ 2</dt><dd>${p2} จาก 25 คะแนน</dd><dt>เวลา</dt><dd>${fmtTime(st.elapsed)} นาที</dd></dl>
      ${miss.length ? `<p>ข้อที่ควรทวน ${miss.join(', ')}</p>` : ''}</section>`;
  }
  function remember(cid, k) { const id = `${cid}/${k}`, r = store.get('am1:recent', []); if (r[0] !== id) store.set('am1:recent', [id, ...r.filter(x => x !== id)].slice(0, 30)); }
  // ปุ่มที่ต้องกดซ้ำเพื่อยืนยัน
  function armed(btn, msg) {
    if (btn.dataset.armed) return true;
    btn.dataset.armed = '1'; const old = btn.textContent; btn.textContent = msg; say(msg);
    setTimeout(() => { if (btn.isConnected) { delete btn.dataset.armed; btn.textContent = old; } }, 4000);
    return false;
  }

  // ---------- ค้นหาบท ----------
  const finder = $('finder'), fIn = $('findInput'), fList = $('findList'); let fSel = 0;
  function find() {
    const words = fIn.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    const hits = INDEX.chapters.filter(c => { const s = subOf(c.subj), t = `${c.title} ${c.strand} ${s.name} ${s.full} บท ${chapterNo(c.id)}`.toLowerCase(); return words.every(w => t.includes(w)); });
    if (!words.length) hits.sort((a, b) => (b.subj === here.subj) - (a.subj === here.subj));
    fSel = 0;
    fList.innerHTML = hits.length ? hits.map((c, i) => `<a class="fi" id="fi${i}" role="option" tabindex="-1" href="#/${c.id}">${icon(c.subj)}<span>${esc(c.title)}</span><span class="w">${esc(subOf(c.subj).name)} บท ${chapterNo(c.id)}</span></a>`).join('')
      : '<div class="empty">ไม่พบบทนี้ ลองพิมพ์คำที่สั้นลง</div>';
    pick(0);
  }
  function pick(i) {
    const all = fList.querySelectorAll('.fi'); if (!all.length) { fIn.removeAttribute('aria-activedescendant'); return; }
    fSel = (i + all.length) % all.length;
    all.forEach((a, j) => a.setAttribute('aria-selected', j === fSel)); all[fSel].scrollIntoView({ block: 'nearest' });
    fIn.setAttribute('aria-activedescendant', all[fSel].id);
  }
  function openFinder() { if (finder.open || !INDEX) return; drawer(false, false); fIn.value = ''; finder.showModal(); find(); fIn.focus(); }
  fIn.oninput = find;
  fIn.onkeydown = e => {
    if (e.key === 'ArrowDown') { e.preventDefault(); pick(fSel + 1); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); pick(fSel - 1); }
    else if (e.key === 'Enter' && !e.isComposing) { e.preventDefault(); fList.querySelectorAll('.fi')[fSel]?.click(); }
  };
  fList.onclick = e => { if (e.target.closest('a')) finder.close(); };
  for (const d of [finder, $('sheet')]) d.addEventListener('click', e => { if (e.target === d) d.close(); });

  // ---------- router ----------
  let routeNo = 0, viaLink = false; const scrolls = {};
  const slug = () => location.hash.replace(/^#\/?/, '');
  let nowAt = slug();
  async function route() {
    clearInterval(timerHandle); if (spy) { spy.disconnect(); spy = null; }
    const token = ++routeNo, h = nowAt = slug(), restore = !viaLink && scrolls[h]; viaLink = false;
    if ($('sheet').open) $('sheet').close(); drawer(false, false);
    const [cid, k] = h.split('/');
    if (chOf(cid)) await renderChapter(cid, k ? parseInt(k, 10) : null, token);
    else { const s = h ? cid : store.get('am1:subj', 'math1'); renderHome(INDEX.chapters.some(c => c.subj === s) ? s : INDEX.chapters[0].subj); }
    if (token !== routeNo) return;
    scrollTo(0, restore || 0);
    if (token > 1) app.focus({ preventScroll: true });
  }

  async function init() {
    $('sideClose').innerHTML = $('sheetClose').innerHTML = icon('x'); $('sideOpen').innerHTML = icon('menu'); $('findIcon').innerHTML = icon('search');
    document.querySelector('.side-search .ic').outerHTML = icon('search'); document.querySelector('.finder-in .ic').outerHTML = icon('search');
    document.querySelector('.side-ext .ic').outerHTML = icon('ext');
    if (/Mac|iPhone|iPad/.test(navigator.platform)) $('findKey').textContent = '⌘K';
    $('sideOpen').onclick = () => drawer(true); $('sideClose').onclick = $('scrim').onclick = () => drawer(false);
    $('sheetClose').onclick = () => $('sheet').close(); $('skip').onclick = () => app.focus();
    document.querySelectorAll('[data-find]').forEach(b => b.onclick = openFinder);
    try { INDEX = await getJSON('data/index.json'); }
    catch { app.innerHTML = '<div class="empty">โหลดข้อมูลไม่สำเร็จ ลองรีเฟรชอีกครั้ง</div>'; return; }
    if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
    document.addEventListener('keydown', e => {
      if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); openFinder(); }
      else if (e.key === 'Escape' && side.classList.contains('open')) drawer(false);
    });
    document.addEventListener('click', e => { const a = e.target.closest('a[href^="#"]'); if (a) { viaLink = a.hash !== location.hash; if (!viaLink) { drawer(false, false); scrollTo(0, 0); } } });
    addEventListener('scroll', () => { if (slug() === nowAt) scrolls[nowAt] = scrollY; }, { passive: true });
    matchMedia('(max-width:860px)').addEventListener('change', () => { if (!narrow()) drawer(false, false); if (!here.cid) renderHome(here.subj); });
    addEventListener('hashchange', route);
    route();
  }
  if (window.katex) init(); else window.addEventListener('load', init);
})();
