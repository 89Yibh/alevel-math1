/* A-Level คณิต 1 — คลังแนวข้อสอบ */
(() => {
  'use strict';
  const app = document.getElementById('app');
  const tabsEl = document.getElementById('tabs');
  let INDEX = null;
  const cache = {};
  let timerHandle = null;

  // ---------- storage (ปลอดภัยเมื่อ localStorage ใช้ไม่ได้) ----------
  const mem = {};
  const store = {
    get(k, d) { try { const v = localStorage.getItem(k); return v == null ? d : JSON.parse(v); } catch { return k in mem ? mem[k] : d; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { mem[k] = v; } },
    del(k) { try { localStorage.removeItem(k); } catch { delete mem[k]; } }
  };
  const keyOf = (cid, k) => `am1:${cid}:${k}`;
  const loadState = (cid, k) => store.get(keyOf(cid, k), { ans: {}, shown: {}, submitted: false, start: null, elapsed: 0 });
  const saveState = (cid, k, s) => store.set(keyOf(cid, k), s);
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
  const stars = lv => '★'.repeat(lv) + '☆'.repeat(5 - lv);
  const fmtNum = x => Number(x).toFixed(2).replace(/\.00$/, '');
  const pts = q => (q.c ? 3 : 5);
  const isRight = (q, a) => {
    if (a == null || a === '') return false;
    if (q.c) return Number(a) === q.a;
    const x = parseFloat(String(a).replace(/,/g, ''));
    return Number.isFinite(x) && Math.abs(x - q.a) < 0.0051;
  };
  const chapterNo = cid => parseInt(cid.slice(2, 4), 10);
  async function getJSON(url) { const r = await fetch(url, { cache: 'no-cache' }); if (!r.ok) throw new Error(r.status); return r.json(); }
  async function chapter(cid) { return cache[cid] || (cache[cid] = await getJSON(`data/${cid}.json`)); }
  const fmtTime = sec => { sec = Math.max(0, Math.floor(sec)); return `${String(Math.floor(sec / 60)).padStart(2, '0')}:${String(sec % 60).padStart(2, '0')}`; };

  function bestOf(cid, k) { return store.get(`am1:best:${cid}:${k}`, null); }

  // ---------- tabs ----------
  function renderTabs(active) {
    const items = [`<a class="tab ${!active ? 'on' : ''}" href="#">หน้าแรก</a>`].concat(
      INDEX.chapters.map(c => `<a class="tab ${active === c.id ? 'on' : ''}" href="#/${c.id}"><span class="no">${chapterNo(c.id)}</span>${esc(c.title.replace(/\s*\(.*\)/, ''))}</a>`));
    tabsEl.innerHTML = items.join('');
    const on = tabsEl.querySelector('.on');
    if (on) on.scrollIntoView({ block: 'nearest', inline: 'center' });
  }

  // ---------- home ----------
  function renderHome() {
    renderTabs(null);
    const groups = {};
    INDEX.chapters.forEach(c => (groups[c.strand] = groups[c.strand] || []).push(c));
    let html = `<section class="hero">
      <h1>แนวข้อสอบ A-Level คณิตศาสตร์ประยุกต์ 1 แยกบท</h1>
      <p>16 บทตามโครงสร้างข้อสอบ (Test Blueprint) · บทละ 4 ชุด ชุดละ 30 ข้อ (ปรนัย 25 + เติมคำตอบ 5 เหมือนสนามจริง) · ชุด 1 → 4 ยากขึ้นเรื่อย ๆ และในแต่ละชุดเรียงจากง่ายไปยาก</p>
      <div class="stats"><div class="stat"><b>${INDEX.chapters.length}</b>บท</div><div class="stat"><b>${INDEX.total.toLocaleString()}</b>ข้อ</div><div class="stat"><b>100</b>คะแนนต่อชุด</div></div>
    </section>`;
    for (const [strand, list] of Object.entries(groups)) {
      html += `<h2 class="strand">${esc(strand)}</h2><div class="grid">`;
      for (const c of list) {
        const dots = [1, 2, 3, 4].map(k => {
          const b = bestOf(c.id, k); const has = c.sets.includes(k);
          return `<span class="dot" title="ชุด ${k}${b != null ? ` · ${b}/100` : ''}">${b != null ? `<i style="width:${b}%"></i>` : ''}</span>`.replace('class="dot"', has ? 'class="dot"' : 'class="dot" style="opacity:.35"');
        }).join('');
        html += `<a class="card" href="#/${c.id}"><div class="cno">บทที่ ${chapterNo(c.id)} · ${c.count} ข้อ</div><div class="cname">${esc(c.title)}</div><div class="dots">${dots}</div></a>`;
      }
      html += `</div>`;
    }
    html += `<div class="note"><b>วิธีใช้</b><ul>
      <li><b>โหมดฝึกทีละข้อ</b> — เลือกคำตอบแล้วรู้ผลทันที กด “ดูเฉลย” เพื่ออ่านวิธีทำ</li>
      <li><b>โหมดจำลองสอบ</b> — ทำครบแล้วกด “ส่งคำตอบ” ได้คะแนนเต็ม 100 (ปรนัยข้อละ 3, เติมคำตอบข้อละ 5) มีนาฬิกาเทียบเวลาจริง 90 นาที</li>
      <li>คำตอบที่ทำไว้บันทึกในเครื่องนี้อัตโนมัติ · ข้อเติมคำตอบตอบเป็นตัวเลข (ทศนิยมไม่เกิน 2 ตำแหน่ง)</li>
      <li>อยากลองข้อสอบจริงย้อนหลังพร้อมเฉลย ดาวน์โหลดได้ที่ <a href="https://mytcas.com/answers" target="_blank" rel="noopener">mytcas.com/answers</a></li>
    </ul></div>`;
    app.innerHTML = html;
  }

  // ---------- chapter / set ----------
  async function renderChapter(cid, k) {
    renderTabs(cid);
    app.innerHTML = '<div class="loading">กำลังโหลด…</div>';
    let ch;
    try { ch = await chapter(cid); } catch { app.innerHTML = '<div class="empty">โหลดบทนี้ไม่สำเร็จ</div>'; return; }
    if (!ch.sets.length) { app.innerHTML = `<div class="ch-head"><h1>${esc(ch.title)}</h1></div><div class="empty">บทนี้กำลังเพิ่มข้อสอบ</div>`; return; }
    if (!k) k = store.get(`am1:last:${cid}`, ch.sets[0].k);
    let set = ch.sets.find(s => s.k === k) || ch.sets[0];
    store.set(`am1:last:${cid}`, set.k);
    const setCards = ch.sets.map(s => {
      const b = bestOf(cid, s.k); const lv = [...new Set(s.qs.map(q => q.lv))];
      return `<a class="set ${s.k === set.k ? 'on' : ''}" href="#/${cid}/${s.k}"><div class="sk">${esc(s.name.split(' · ')[0])}</div>
        <div class="sd">${esc(s.name.split(' · ')[1] || '')} · <span class="stars">${stars(Math.max(...lv))}</span></div>
        <div class="best">${b != null ? `คะแนนดีสุด <b>${b}</b>/100` : '<span style="color:var(--muted)">ยังไม่ได้ส่ง</span>'}</div></a>`;
    }).join('');
    app.innerHTML = `<div class="ch-head"><div class="strandlbl">บทที่ ${chapterNo(cid)} · ${esc(ch.strand)}</div><h1>${esc(ch.title)}</h1></div>
      <div class="sets">${setCards}</div><div id="exam"></div>`;
    renderSet(cid, set);
  }

  function renderSet(cid, set) {
    const host = document.getElementById('exam');
    const st = loadState(cid, set.k);
    if (mode === 'exam' && !st.submitted && st.start == null) { st.start = Date.now(); saveState(cid, set.k, st); }
    const answered = () => set.qs.filter(q => st.ans[q.n] != null && st.ans[q.n] !== '').length;

    const bar = `<div class="bar">
      <div class="seg" role="tablist"><button data-mode="practice" class="${mode === 'practice' ? 'on' : ''}">ฝึกทีละข้อ</button><button data-mode="exam" class="${mode === 'exam' ? 'on' : ''}">จำลองสอบ</button></div>
      ${mode === 'exam' ? `<button class="btn primary" id="submit" ${st.submitted ? 'disabled' : ''}>ส่งคำตอบ</button>` : ''}
      <button class="btn" id="reset">ล้างคำตอบ</button>
      <span class="progress" id="prog">ทำแล้ว ${answered()}/30</span>
      ${mode === 'exam' ? `<span class="timer" id="timer"></span>` : ''}
    </div><div id="resultBox"></div>`;

    const qHtml = q => {
      const a = st.ans[q.n];
      const reveal = st.submitted || (mode === 'practice' && a != null && a !== '');
      const right = isRight(q, a);
      const cls = reveal && a != null && a !== '' ? (right ? 'right' : 'wrong') : '';
      let body = '';
      if (q.c) {
        body = `<div class="choices">` + q.c.map((c, i) => {
          const idx = i + 1; let c2 = '';
          if (reveal) { if (idx === q.a) c2 = 'correct'; else if (Number(a) === idx) c2 = 'incorrect'; }
          else if (Number(a) === idx) c2 = 'sel';
          return `<button class="choice ${c2}" data-n="${q.n}" data-c="${idx}" ${reveal ? 'disabled' : ''}><span class="cn">${idx}</span><span>${rich(c)}</span></button>`;
        }).join('') + `</div>`;
      } else {
        const v = a == null ? '' : esc(a);
        let verdict = '';
        if (reveal && a !== '' && a != null) verdict = right ? `<span class="verdict ok">ถูกต้อง ✓</span>` : `<span class="verdict no">ยังไม่ถูก ✗</span>`;
        body = `<div class="fill"><input inputmode="decimal" placeholder="ตอบเป็นตัวเลข" data-n="${q.n}" value="${v}" ${reveal ? 'disabled' : ''}>
          ${!reveal ? `<button class="btn" data-check="${q.n}">${mode === 'practice' ? 'ตรวจ' : 'บันทึก'}</button>` : ''}${verdict}</div>`;
      }
      const shown = st.shown[q.n] || false;
      const canShow = mode === 'practice' || st.submitted;
      const sol = shown && canShow ? `<div class="sol"><span class="key">เฉลย: ${q.c ? `ข้อ ${q.a}` : fmtNum(q.a)}</span>${rich(q.s)}</div>` : '';
      return `<article class="q ${cls}" id="q${q.n}">
        <div class="qhead"><span class="qno">${q.n}</span><span class="stars" title="ระดับความยาก">${stars(q.lv)}</span><span class="topic">${esc(q.tp)}</span><span>${q.c ? '3 คะแนน' : '5 คะแนน'}</span></div>
        <div class="qtext">${rich(q.q)}</div>${body}
        <div class="qfoot">${canShow ? `<button class="linkbtn" data-sol="${q.n}">${shown ? 'ซ่อนเฉลย' : 'ดูเฉลย'}</button>` : ''}</div>${sol}
      </article>`;
    };
    const part1 = set.qs.filter(q => q.c), part2 = set.qs.filter(q => !q.c);
    host.innerHTML = bar +
      `<div class="part">ตอนที่ 1 ปรนัย 5 ตัวเลือก <small>(${part1.length} ข้อ ข้อละ 3 คะแนน)</small></div>` + part1.map(qHtml).join('') +
      `<div class="part">ตอนที่ 2 เติมคำตอบเป็นตัวเลข <small>(${part2.length} ข้อ ข้อละ 5 คะแนน)</small></div>` + part2.map(qHtml).join('');

    if (st.submitted) showResult(cid, set, st);

    // timer
    clearInterval(timerHandle);
    const tEl = document.getElementById('timer');
    if (tEl) {
      const tick = () => {
        const sec = st.submitted ? st.elapsed : (Date.now() - st.start) / 1000;
        tEl.textContent = `⏱ ${fmtTime(sec)} / 90:00`;
        tEl.style.color = !st.submitted && sec > 5400 ? 'var(--bad)' : '';
      };
      tick(); if (!st.submitted) timerHandle = setInterval(tick, 1000);
    }

    const rerender = keepScroll => { const y = window.scrollY; renderSet(cid, set); if (keepScroll) window.scrollTo(0, y); };

    host.querySelectorAll('[data-mode]').forEach(b => b.onclick = () => { mode = b.dataset.mode; store.set('am1:mode', mode); rerender(true); });
    host.querySelector('#reset').onclick = () => {
      if (!confirmReset()) return;
      store.del(keyOf(cid, set.k)); rerender(false); window.scrollTo(0, document.getElementById('exam').offsetTop - 120);
    };
    const sub = host.querySelector('#submit');
    if (sub) sub.onclick = () => {
      const left = 30 - answered();
      if (left > 0 && !armed(sub, `ยังไม่ได้ทำ ${left} ข้อ — กดอีกครั้งเพื่อส่ง`)) return;
      st.submitted = true; st.elapsed = (Date.now() - (st.start || Date.now())) / 1000;
      const score = set.qs.reduce((s, q) => s + (isRight(q, st.ans[q.n]) ? pts(q) : 0), 0);
      st.score = score; saveState(cid, set.k, st);
      const b = bestOf(cid, set.k); if (b == null || score > b) store.set(`am1:best:${cid}:${set.k}`, score);
      rerender(false);
      document.getElementById('resultBox').scrollIntoView({ behavior: 'smooth', block: 'start' });
    };
    host.querySelectorAll('.choice').forEach(b => b.onclick = () => {
      st.ans[b.dataset.n] = Number(b.dataset.c);
      saveState(cid, set.k, st); rerender(true);
    });
    host.querySelectorAll('[data-check]').forEach(b => b.onclick = () => {
      const n = b.dataset.check; const inp = host.querySelector(`input[data-n="${n}"]`);
      const v = inp.value.trim(); if (v === '') return;
      st.ans[n] = v; saveState(cid, set.k, st); rerender(true);
    });
    host.querySelectorAll('.fill input').forEach(inp => {
      inp.addEventListener('keydown', e => { if (e.key === 'Enter') host.querySelector(`[data-check="${inp.dataset.n}"]`)?.click(); });
      if (mode === 'exam') inp.addEventListener('change', () => { st.ans[inp.dataset.n] = inp.value.trim(); saveState(cid, set.k, st); document.getElementById('prog').textContent = `ทำแล้ว ${answered()}/30`; });
    });
    host.querySelectorAll('[data-sol]').forEach(b => b.onclick = () => {
      const n = b.dataset.sol; st.shown[n] = !st.shown[n]; saveState(cid, set.k, st); rerender(true);
    });
  }

  let resetArmed = 0;
  function confirmReset() {
    const now = Date.now();
    const btn = document.getElementById('reset');
    if (now - resetArmed < 4000) { resetArmed = 0; return true; }
    resetArmed = now; btn.textContent = 'กดอีกครั้งเพื่อยืนยันล้าง';
    setTimeout(() => { if (btn.isConnected) btn.textContent = 'ล้างคำตอบ'; }, 4000);
    return false;
  }
  function armed(btn, msg) {
    if (btn.dataset.armed) return true;
    btn.dataset.armed = '1'; const old = btn.textContent; btn.textContent = msg;
    setTimeout(() => { if (btn.isConnected) { delete btn.dataset.armed; btn.textContent = old; } }, 4000);
    return false;
  }

  function showResult(cid, set, st) {
    let mc = 0, fi = 0, nr = 0;
    set.qs.forEach(q => { if (isRight(q, st.ans[q.n])) { nr++; q.c ? mc += 3 : fi += 5; } });
    const grid = set.qs.map(q => `<a href="#q${q.n}" data-jump="${q.n}" class="${isRight(q, st.ans[q.n]) ? 'r' : 'w'}">${q.n}</a>`).join('');
    const box = document.getElementById('resultBox');
    box.innerHTML = `<div class="result"><div class="big">${mc + fi} / 100</div>
      <div class="row"><span>ถูก ${nr}/30 ข้อ</span><span>ตอนที่ 1: ${mc}/75</span><span>ตอนที่ 2: ${fi}/25</span><span>เวลา ${fmtTime(st.elapsed)}</span></div>
      <div class="mini">${grid}</div>
      <div style="margin-top:8px;font-size:14px;color:var(--muted)">กดเลขข้อเพื่อไปดู · กด “ดูเฉลย” ใต้แต่ละข้อเพื่ออ่านวิธีทำ · กด “ล้างคำตอบ” เพื่อทำใหม่</div></div>`;
    box.querySelectorAll('[data-jump]').forEach(a => a.onclick = e => { e.preventDefault(); document.getElementById('q' + a.dataset.jump).scrollIntoView({ behavior: 'smooth', block: 'center' }); });
  }

  // ---------- router ----------
  async function route() {
    clearInterval(timerHandle);
    const h = location.hash.replace(/^#\/?/, '');
    if (!h || h.startsWith('q')) { if (!h) { renderHome(); window.scrollTo(0, 0); } return; }
    const [cid, k] = h.split('/');
    if (!INDEX.chapters.some(c => c.id === cid)) { renderHome(); return; }
    await renderChapter(cid, k ? parseInt(k, 10) : null);
    if (k) { const ex = document.getElementById('exam'); if (ex) window.scrollTo(0, Math.max(0, ex.offsetTop - 110)); }
    else window.scrollTo(0, 0);
  }

  async function init() {
    try { INDEX = await getJSON('data/index.json'); }
    catch { app.innerHTML = '<div class="empty">โหลดข้อมูลไม่สำเร็จ ลองรีเฟรชอีกครั้ง</div>'; return; }
    window.addEventListener('hashchange', route);
    route();
  }
  if (window.katex) init(); else window.addEventListener('load', init);
})();
