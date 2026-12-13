/* ============================================================
   终末之诗及闪烁标语汉化 — 交互
   ============================================================ */
(() => {
'use strict';
const D = window.SITE_DATA;
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

/* ---------- 公共工具 ---------- */
function esc(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}
// MC 颜色码集合（0-9 a-f，k=乱码，r=重置）
const MC_CODES = new Set('0123456789abcdefk'.split(''));
// 深色背景下的亮色映射（原版色太暗）
const MCB = {
  '0': '#666', '1': '#5555ff', '2': '#55ff55', '3': '#55ffff', '4': '#ff5555',
  '5': '#ff55ff', '6': '#ffaa00', '7': '#aaaaaa', '8': '#888', '9': '#8888ff',
  'a': '#88ff88', 'b': '#88ffff', 'c': '#ff8888', 'd': '#ff88ff', 'e': '#ffff88',
  'f': '#ffffff'
};
// 通用 MC § 码 → HTML（变色 / §k 乱码段闪烁）
function mcRender(text) {
  let out = '', cur = null, garbled = false, buf = '';
  const flush = () => {
    if (!buf) return;
    let html = esc(buf);
    if (cur) html = `<span style="color:${cur}">${html}</span>`;
    if (garbled) html = `<span class="garble">${html}</span>`;
    out += html; buf = '';
  };
  for (let i = 0; i < text.length; i++) {
    const ch = text[i];
    if (ch === '§' && i + 1 < text.length) {
      const c = text[i + 1]; i++;
      if (c === 'k') { flush(); garbled = !garbled; }
      else if (c === 'r') { flush(); cur = null; garbled = false; }
      else if (MC_CODES.has(c)) { flush(); cur = MCB[c] || null; }
      else flush();
    } else {
      buf += ch;
    }
  }
  flush();
  return out;
}

/* ---------- 星空（末地粒子） ---------- */
(() => {
  const cv = $('#stars'); if (!cv) return;
  const ctx = cv.getContext('2d');
  let W, H, stars = [], mx = 0, my = 0;
  const SIZE = () => { W = cv.width = innerWidth; H = cv.height = innerHeight; };
  SIZE(); addEventListener('resize', SIZE);
  const N = () => Math.min(140, Math.floor(W * H / 14000));
  const mk = () => ({
    x: Math.random() * W, y: Math.random() * H,
    r: Math.random() * 1.7 + .3,
    v: Math.random() * .22 + .04,
    a: Math.random() * .5 + .15,
    tw: Math.random() * Math.PI * 2,
    hue: Math.random() < .25 ? '192,132,252' : (Math.random() < .12 ? '125,211,252' : '233,228,245')
  });
  const init = () => { stars = Array.from({ length: N() }, mk); };
  init(); addEventListener('resize', init);
  addEventListener('pointermove', e => { mx = e.clientX / W - .5; my = e.clientY / H - .5; });
  let t = 0;
  (function loop() {
    t += .016;
    ctx.clearRect(0, 0, W, H);
    for (const s of stars) {
      s.y -= s.v; if (s.y < -4) { s.y = H + 4; s.x = Math.random() * W; }
      const tw = .6 + Math.sin(t * 1.4 + s.tw) * .4;
      const px = s.x + mx * 30 * s.r, py = s.y + my * 18 * s.r;
      ctx.beginPath();
      ctx.arc(px, py, s.r, 0, 7);
      ctx.fillStyle = `rgba(${s.hue},${(s.a * tw).toFixed(3)})`;
      ctx.fill();
    }
    if (!reduced) requestAnimationFrame(loop);
  })();
})();

/* ---------- 光标光晕 ---------- */
(() => {
  const g = $('#cursor-glow'); if (!g || reduced) return;
  let x = innerWidth / 2, y = innerHeight / 3, tx = x, ty = y;
  addEventListener('pointermove', e => { tx = e.clientX; ty = e.clientY; g.style.opacity = 1; });
  (function loop() {
    x += (tx - x) * .08; y += (ty - y) * .08;
    g.style.left = x + 'px'; g.style.top = y + 'px';
    requestAnimationFrame(loop);
  })();
})();

/* ---------- 滚动进度 & 导航 ---------- */
(() => {
  const bar = $('#scrollbar'), nav = $('#nav');
  const on = () => {
    const h = document.documentElement;
    const p = h.scrollTop / Math.max(1, h.scrollHeight - innerHeight);
    bar.style.width = (p * 100).toFixed(2) + '%';
    nav.classList.toggle('scrolled', h.scrollTop > 40);
    // 滚过公告条高度后隐藏它，避免遮挡顶部内容
    document.body.classList.toggle('scrolled', h.scrollTop > 120);
  };
  addEventListener('scroll', on, { passive: true }); on();
  // 当前页导航高亮
  const page = document.body.dataset.page;
  $$('#nav-links a[data-nav]').forEach(a => {
    if (a.dataset.nav === page) { a.classList.add('active'); a.setAttribute('aria-current', 'page'); }
  });

  // 主站 / 镜像站切换：按当前域名显示另一侧的入口，并停在同一个页面
  const MIRROR_HOST = 'epsl.pages.dev';
  const MAIN_PATH = '/MC-End_Poem_and_Splash_Text_Localization';
  const mirrorLink = $('#nav-mirror');
  if (mirrorLink) {
    const onMirror = location.hostname === MIRROR_HOST;
    // 镜像站是干净路径（/poem），主站是 /poem.html
    const slug = page === 'home' ? '' : page;
    if (onMirror) {
      mirrorLink.href = `https://chalkyduke-dot.github.io${MAIN_PATH}/${slug ? slug + '.html' : ''}`;
      mirrorLink.textContent = '主站';
      mirrorLink.title = '当前为国内镜像站，切换到 GitHub Pages 主站';
    } else {
      mirrorLink.href = `https://${MIRROR_HOST}/${slug}`;
      mirrorLink.textContent = '镜像';
      mirrorLink.title = '主站访问慢？切换到国内镜像站 epsl.pages.dev';
    }
  }

  const burger = $('#nav-burger'), links = $('#nav-links');
  burger?.addEventListener('click', () => {
    burger.classList.toggle('open'); links.classList.toggle('open');
  });
  $$('#nav-links a').forEach(a => a.addEventListener('click', () => {
    burger.classList.remove('open'); links.classList.remove('open');
  }));
})();

/* ---------- 公告条 ---------- */
(() => {
  const n = $('#notice'); if (!n) return;
  if (sessionStorage.getItem('notice-closed')) n.classList.add('hide');
  $('#notice-close')?.addEventListener('click', () => {
    n.classList.add('hide'); sessionStorage.setItem('notice-closed', '1');
  });
})();

/* ---------- 闪烁标语墙 ---------- */
(() => {
  const wrap = $('#splash-track-wrap'); if (!wrap) return;
  const S = D.splashes;
  const row = (items, i, rev) => {
    const cells = items.map((s, idx) => {
      const n = i * items.length + idx + 1;
      let cls = 'splash-item', body;
      if (s.includes('§')) { cls += ' rainbow'; body = mcRender(s); }
      else if (n === 552 || n === S.length) { cls += ' hl'; body = esc(s); }
      else body = esc(s);
      return `<span class="${cls}"><span class="n">${n}</span>${body}</span>`;
    }).join('');
    // 无缝循环：内容复制一份
    return `<div class="splash-track${rev ? ' rev' : ''}" style="--dur:${Math.max(36, items.length * 1.5)}s">${cells}${cells}</div>`;
  };
  const rows = document.body.dataset.page === 'home' ? 3 : 5;
  const per = Math.ceil(S.length / rows);
  let html = '';
  for (let r = 0; r < rows; r++) {
    html += row(S.slice(r * per, (r + 1) * per), r, r % 2 === 1);
  }
  wrap.innerHTML = html;
})();

/* ---------- 终末之诗（整页 / 首页节选） ---------- */
(() => {
  const box = $('#poem-lines') || $('#poem-excerpt');
  if (!box) return;
  const isExcerpt = !$('#poem-lines');
  const nameInput = $('#player-name');
  if (nameInput) {
    const saveName = localStorage.getItem('mc-name') || '';
    if (saveName) nameInput.value = saveName;
  }

  // 一行诗按 MC § 码解析（与游戏行为一致）：
  //  §k 切换乱码（持续到 §k/§r），颜色码即时生效且不影响乱码状态，
  //  §r/§f 重置；PLAYERNAME 替换为玩家名
  const renderLine = (sp, raw, name) => {
    let text = raw;
    if (name) text = text.replaceAll('PLAYERNAME', `\u0000${name}\u0000`);
    const parts = [];
    let buf = '', color = null, garbled = false;
    const flush = () => {
      if (!buf) return;
      // \u0000name\u0000 占位：偶数段=普通文本，奇数段=玩家名
      const segs = buf.split('\u0000');
      let html = '';
      for (let k = 0; k < segs.length; k++) {
        html += k % 2 === 1
          ? `<span class="pname">${esc(segs[k])}</span>`
          : esc(segs[k]);
      }
      if (color) html = `<span style="color:${MCB[color]}">${html}</span>`;
      if (garbled) html = `<span class="garble">${html}</span>`;
      parts.push(html);
      buf = '';
    };
    for (let i = 0; i < text.length; i++) {
      const ch = text[i];
      if (ch === '§' && i + 1 < text.length) {
        const code = text[i + 1]; i++;
        if (code === 'k') { flush(); garbled = !garbled; }
        else if (code === 'r') { flush(); color = null; garbled = false; }
        else if (code === 'f') { flush(); color = null; }
        else if (MC_CODES.has(code)) { flush(); color = code; }
        else flush();
      } else {
        buf += ch;
      }
    }
    flush();
    return `<p class="poem-line sp${sp}">${parts.join('')}</p>`;
  };

  // 首页只展示开头 10 行正文
  const lines = isExcerpt ? D.poem.slice(0, 10) : D.poem;

  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: .01, rootMargin: '0px 0px -5%' });
  const observeLines = () => $$('.poem-line', box)
    .forEach(l => { if (!l.classList.contains('in')) io.observe(l); });

  // 兜底：IntersectionObserver 在部分移动端浏览器/快速滚动时会漏判，
  // 导致诗行永久停在 opacity:0。滚动时用几何位置再补一次判定。
  const revealInView = () => {
    const vh = innerHeight;
    $$('.poem-line:not(.in)', box).forEach(l => {
      const r = l.getBoundingClientRect();
      if (r.top < vh * 0.95 && r.bottom > -vh * 0.2) {
        l.classList.add('in'); io.unobserve(l);
      }
    });
  };
  let ticking = false;
  addEventListener('scroll', () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => { revealInView(); ticking = false; });
  }, { passive: true });
  addEventListener('resize', revealInView);

  const build = () => {
    const name = nameInput ? nameInput.value.trim() : '';
    box.innerHTML = lines.map(([sp, text]) => renderLine(sp, text, name)).join('');
    observeLines();
    // 首屏内的行立即显示，避免等待 observer 回调
    revealInView();
    setTimeout(revealInView, 120);
  };
  nameInput?.addEventListener('input', () => {
    localStorage.setItem('mc-name', nameInput.value);
    build();
  });
  build();
})();

/* ---------- 闪烁标语完整列表（标语页） ---------- */
(() => {
  const ol = $('#splash-grid'); if (!ol) return;
  const S = D.splashes;
  const filter = $('#splash-filter');
  const countEl = $('#splash-count');
  const html = S.map((s, i) => {
    const n = i + 1;
    let cls = '', body;
    if (s.includes('§')) { cls = ' rainbow'; body = mcRender(s); }
    else if (n === 552 || n === S.length) { cls = ' hl'; body = esc(s); }
    else body = esc(s);
    return `<li class="splash-cell${cls}" data-text="${esc(s)}"><span class="n">${n}</span>${body}</li>`;
  }).join('');
  ol.innerHTML = html;
  const cells = $$('.splash-cell', ol);
  filter?.addEventListener('input', () => {
    const q = filter.value.trim().toLowerCase();
    let shown = 0;
    cells.forEach(c => {
      const hit = !q || c.dataset.text.toLowerCase().includes(q);
      c.classList.toggle('hide', !hit);
      if (hit) shown++;
    });
    if (countEl) countEl.textContent = q ? `匹配 ${shown} 条` : `共 ${S.length} 条`;
  });
})();

/* ---------- 末影人 ---------- */
(() => {
  const e = $('#enderman'), layer = $('#whisper-layer'); if (!e) return;
  const hero = $('.hero');
  let baseX = 0, baseY = 0, tx = 0, ty = 0, x = 0, y = 0;
  const place = () => {
    baseX = e.offsetLeft; baseY = e.offsetTop;
  };
  place();
  addEventListener('resize', place);
  const whispers = D.poem.filter(([, t]) => !t.includes('§k') && t.length < 34).map(([, t]) => t);
  let last = 0;
  e.addEventListener('click', ev => {
    const now = Date.now();
    if (now - last < 900) return;
    last = now;
    e.classList.remove('teleport'); void e.offsetWidth; e.classList.add('teleport');
    // 闪现到另一位置
    const r = hero.getBoundingClientRect();
    e.style.right = (8 + Math.random() * (r.width / 12)) + 'px';
    e.style.bottom = (60 + Math.random() * (r.height / 4)) + 'px';
    setTimeout(() => { e.style.right = ''; e.style.bottom = ''; }, 1600);
    // 低语
    const w = document.createElement('span');
    w.className = 'whisper';
    w.textContent = '「 ' + whispers[Math.floor(Math.random() * whispers.length)] + ' 」';
    w.style.left = (ev.clientX - r.left - 40) + 'px';
    w.style.top = (ev.clientY - r.top - 30) + 'px';
    layer.appendChild(w);
    setTimeout(() => w.remove(), 3400);
  });
  // 随机眨眼
  setInterval(() => {
    e.classList.add('blink');
    setTimeout(() => e.classList.remove('blink'), 160);
  }, 3200);
  // 视差
  addEventListener('pointermove', ev => {
    tx = (ev.clientX / innerWidth - .5) * 14;
    ty = (ev.clientY / innerHeight - .5) * 10;
  }, { passive: true });
  (function loop() {
    x += (tx - x) * .04; y += (ty - y) * .04;
    e.style.translate = `${x}px ${y}px`;
    requestAnimationFrame(loop);
  })();
})();

/* ---------- 入场动画 ---------- */
(() => {
  const els = $$('.section-title, .section-sub, .dl-card, .dl-step, .compat-table, .dl-steps-title, .dl-more, .join-channels, .poem-controls, .guide-card, .feature-item, .page-head-inner');
  if (!els.length) return;
  const io = new IntersectionObserver(es => es.forEach(en => {
    if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
  }), { threshold: .01 });
  els.forEach(el => { el.classList.add('reveal'); io.observe(el); });

  // 兜底：滚动/缩放时按几何位置补判，避免快速滚动漏判导致永久隐形
  const sweep = () => {
    const vh = innerHeight;
    $$('.reveal:not(.in)').forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.top < vh * 0.92 && r.bottom > 0) { el.classList.add('in'); io.unobserve(el); }
    });
  };
  let tick = false;
  const onScroll = () => {
    if (tick) return;
    tick = true;
    requestAnimationFrame(() => { sweep(); tick = false; });
  };
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', sweep);
  sweep();
  setTimeout(sweep, 150);
})();

/* ---------- 下载清单 ---------- */
(() => {
  const box = $('#dl-groups'); if (!box) return;
  const base = 'https://github.com/chalkyduke-dot/MC-End_Poem_and_Splash_Text_Localization/releases/download/v1.1.1/';
  const packs = [
    '1.13 – 1.14.4', '1.15 – 1.16.1', '1.16.2 – 1.16.5', '1.17 – 1.17.1',
    '1.18 – 1.18.1', '1.18.2', '1.19 – 1.19.3', '1.19.4',
    '1.20 – 1.20.1', '1.20.2', '1.20.3 – 1.20.4', '1.20.5 – 1.20.6',
    '1.21 – 1.21.1', '1.21.11', '1.21.2 – 1.21.3', '1.21.4',
    '1.21.5', '1.21.6', '1.21.7 – 1.21.8', '1.21.9 – 1.21.10',
    '26.1 – 26.1.2', '26.2', '26.3'
  ];
  const ic = '<svg viewBox="0 0 16 16" aria-hidden="true"><path fill="currentColor" d="M8 1a.75.75 0 0 1 .75.75v6.69l2.22-2.22a.75.75 0 1 1 1.06 1.06l-3.5 3.5a.75.75 0 0 1-1.06 0l-3.5-3.5a.75.75 0 1 1 1.06-1.06l2.22 2.22V1.75A.75.75 0 0 1 8 1Zm-5 9.5a.75.75 0 0 1 1.5 0v1.5c0 1.1.9 2 2 2h5c1.1 0 2-.9 2-2v-1.5a.75.75 0 0 1 1.5 0v1.5A3.5 3.5 0 0 1 11.5 17h-7A3.5 3.5 0 0 1 1 14v-1.5a.75.75 0 0 1 .75-.75Z"/></svg>';
  const slug = v => 'end-splash-cn-' + v.replace(/\s/g, '').replace(/–/g, '-').replace(/\./g, '.') + '.zip';
  box.innerHTML = packs.map(v => `<a class="dl-pack" href="${base + encodeURIComponent(slug(v))}" target="_blank" rel="noopener"><span>${v}</span>${ic}</a>`).join('');
})();
})();
