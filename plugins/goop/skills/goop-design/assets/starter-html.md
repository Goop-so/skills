# starter.html

A worked page in the Goop look: the code block below is the page, whole.

```html
<!doctype html>
<!-- Goop look · MIT License · Copyright (c) 2026 Goop · https://github.com/Goop-so/skills -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Studio money</title>
<style>
/* Put the code block of assets/goop-css.md here, whole and unchanged: copy it with a command where you can; never trim or approximate it. */
html, body { margin: 0; }
</style>
</head>
<body class="goop">
<div class="g-app" data-look="goop">
  <nav class="g-sidebar" aria-label="Main">
    <button class="g-nav-item" aria-current="page"><svg class="g-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 13a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -6"/><path d="M15 9a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v10a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -10"/><path d="M9 5a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -14"/><path d="M4 20h14"/></svg>Overview</button>
    <button class="g-nav-item"><svg class="g-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2"/></svg>Projects</button>
    <button class="g-nav-item"><svg class="g-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8"/><path d="M3 10l18 0"/><path d="M7 15l.01 0"/><path d="M11 15l2 0"/></svg>Invoices</button>
    <button class="g-nav-item"><svg class="g-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065"/><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0"/></svg>Settings</button>
  </nav>

  <main class="g-panel">
    <header class="g-topbar">
      <span class="g-topbar-title">Overview</span>
      <span style="flex:1"></span>
      <button class="g-btn ghost icon" id="mode" aria-label="Switch light or dark"><svg class="g-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3c.132 0 .263 0 .393 0a7.5 7.5 0 0 0 7.92 12.446a9 9 0 1 1 -8.313 -12.454l0 .008"/></svg></button>
    </header>

    <div class="g-page">
      <div class="g-page-header">
        <div>
          <h1 class="g-page-title">November 2026</h1>
          <p class="g-page-desc">Day 17 of 30. The team's money so far this month.</p>
        </div>
        <div class="g-seg" role="group" aria-label="Range" id="range">
          <button aria-pressed="false">Week</button><button aria-pressed="true">Month</button><button aria-pressed="false">Year</button>
        </div>
      </div>

      <div class="g-split">
        <div class="g-grid">
          <div class="g-grid g-cols-2">
            <section class="g-card"><div class="g-card-body"><span class="g-stat-label">Money in</span>
              <div class="g-stat-row"><span class="g-stat-value">€48,263</span><span class="g-trend up"><svg class="g-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5l0 14"/><path d="M18 11l-6 -6"/><path d="M6 11l6 -6"/></svg>+6%</span></div></div></section>
            <section class="g-card"><div class="g-card-body"><span class="g-stat-label">Money out</span>
              <div class="g-stat-row"><span class="g-stat-value">€31,618</span><span class="g-trend down"><svg class="g-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5l0 14"/><path d="M18 11l-6 -6"/><path d="M6 11l6 -6"/></svg>+8%</span></div></div></section>
            <section class="g-card"><div class="g-card-body"><span class="g-stat-label">Balance</span><span class="g-stat-value">€80,782</span></div></section>
            <section class="g-card"><div class="g-card-body"><span class="g-stat-label">Bills unpaid</span><span class="g-stat-value" id="unpaid">€2,235</span></div></section>
          </div>

          <section class="g-card">
            <header class="g-card-header"><div><h2 class="g-card-title">Balance by day</h2><p class="g-card-desc">1 to 17 November, against October</p></div></header>
            <div class="g-card-body">
              <svg class="g-chart" id="chart" height="240" role="img" aria-label="Balance by day: November above October most days, ending near €80,782"></svg>
              <div class="g-legend"><span><i class="g-dot" style="background:var(--chart-1)"></i>November</span><span><i class="g-dot" style="background:var(--chart-2);border-radius:2px"></i>October</span></div>
            </div>
          </section>
        </div>

        <div class="g-grid">
          <section class="g-card">
            <header class="g-card-header"><h2 class="g-card-title">Due this week</h2></header>
            <ul class="g-list" id="due"></ul>
          </section>
          <section class="g-card">
            <header class="g-card-header"><h2 class="g-card-title">Latest</h2></header>
            <ul class="g-list" id="latest"></ul>
          </section>
        </div>
      </div>
    </div>
  </main>

  <nav class="g-tabbar" aria-label="Main">
    <button aria-current="page"><svg class="g-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 13a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -6"/><path d="M15 9a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v10a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -10"/><path d="M9 5a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -14"/><path d="M4 20h14"/></svg><span>Overview</span></button>
    <button><svg class="g-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2"/></svg><span>Projects</span></button>
    <button><svg class="g-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8"/><path d="M3 10l18 0"/><path d="M7 15l.01 0"/><path d="M11 15l2 0"/></svg><span>Invoices</span></button>
    <button><svg class="g-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065"/><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0"/></svg><span>Settings</span></button>
  </nav>
</div>

<script>
  // sample data: a small studio's month
  const due = [
    { name: 'Business insurance', when: 'Due Wednesday', amount: 612 },
    { name: 'Audio storage', when: 'Due Thursday', amount: 1186 },
    { name: 'Cloud hosting', when: 'Due Friday', amount: 437 },
  ];
  const latest = [
    { name: 'Card payments for November', when: 'Today', amount: 14863 },
    { name: 'Transcription service', when: 'Yesterday', amount: -6194 },
    { name: 'Eastgate Library paid a year', when: 'Monday', amount: 1548 },
    { name: 'Train fares', when: 'Monday', amount: -376 },
  ];
  const eur = (n) => (n < 0 ? '−' : '') + '€' + Math.abs(n).toLocaleString('en-GB');
  const row = (title, desc, end) => {
    const li = document.createElement('li'); li.className = 'g-row';
    const main = document.createElement('div'); main.className = 'g-row-main';
    const t = document.createElement('span'); t.className = 'g-row-title'; t.textContent = title;
    const d = document.createElement('span'); d.className = 'g-row-desc'; d.textContent = desc;
    main.append(t, d); li.append(main);
    if (end) li.append(end);
    return li;
  };
  function drawDue() {
    const ul = document.getElementById('due'); ul.replaceChildren();
    if (!due.length) { const e = document.createElement('li'); e.className = 'g-empty'; e.innerHTML = '<strong>All paid</strong>Nothing else is due this week.'; ul.append(e); }
    due.forEach((bill, i) => {
      const b = document.createElement('button'); b.className = 'g-btn sm'; b.textContent = 'Pay';
      b.onclick = () => { latest.unshift({ name: bill.name, when: 'Just now', amount: -bill.amount }); due.splice(i, 1); drawDue(); drawLatest(); toast('Paid ' + bill.name); };
      ul.append(row(bill.name, bill.when + ', ' + eur(bill.amount), b));
    });
    document.getElementById('unpaid').textContent = eur(due.reduce((s, b) => s + b.amount, 0));
  }
  function drawLatest() {
    const ul = document.getElementById('latest'); ul.replaceChildren();
    latest.slice(0, 5).forEach((t) => { const end = document.createElement('span'); end.className = 'g-row-end'; end.textContent = (t.amount > 0 ? '+' : '') + eur(t.amount); ul.append(row(t.name, t.when, end)); });
  }
  function toast(text) {
    document.querySelector('.g-toast')?.remove();
    const el = document.createElement('div'); el.className = 'g-toast'; el.setAttribute('role', 'status'); el.textContent = text;
    document.body.append(el); setTimeout(() => el.remove(), 2400);
  }
  // a line chart drawn as SVG: grid, ticks, a soft area under the main series, a dashed comparison
  const nov = [64, 64, 51, 53, 56, 55, 55, 58, 58, 58, 62, 61, 61, 67, 67, 66, 81];
  const oct = [58, 58, 46, 47, 49, 49, 48, 52, 51, 51, 50, 55, 55, 54, 58, 57, 57];
  function drawChart() {
    const svg = document.getElementById('chart'); const W = svg.clientWidth, H = 240, L = 44, R = 64, T = 8, B = 24;
    const x = (i) => L + (i * (W - L - R)) / (nov.length - 1), y = (v) => T + (1 - v / 100) * (H - T - B);
    const line = (d) => d.map((v, i) => (i ? 'L' : 'M') + x(i).toFixed(1) + ',' + y(v).toFixed(1)).join('');
    const tick = (left, top, words, anchor) => '<text class="tick" x="' + left + '" y="' + top + '"' + (anchor ? ' text-anchor="' + anchor + '"' : '') + '>' + words + '</text>';
    const path = (kind, d) => '<path class="line ' + kind + '" d="' + d + '"/>';
    let s = '<defs><linearGradient id="fill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--chart-1)" stop-opacity=".22"/><stop offset="1" stop-color="var(--chart-1)" stop-opacity="0"/></linearGradient></defs>';
    [0, 25, 50, 75, 100].forEach((v) => { s += '<line class="grid" x1="' + L + '" x2="' + (W - R) + '" y1="' + y(v) + '" y2="' + y(v) + '"/>' + tick(L - 8, y(v) + 4, '€' + (v ? v + 'k' : 0), 'end'); });
    nov.forEach((_, i) => { s += tick(x(i), H - 6, i + 1, 'middle'); });
    s += '<path fill="url(#fill)" d="' + line(nov) + 'L' + x(nov.length - 1) + ',' + y(0) + 'L' + x(0) + ',' + y(0) + 'Z"/>';
    s += path('s2 dashed', line(oct)) + path('s1', line(nov));
    s += tick(W - R + 8, y(nov[nov.length - 1]) + 4, 'November') + tick(W - R + 8, y(oct[oct.length - 1]) + 4, 'October');
    svg.innerHTML = s;
  }
  const places = ['.g-sidebar button', '.g-tabbar button'].map((q) => [...document.querySelectorAll(q)]);
  places.forEach((list) => list.forEach((btn, i) => btn.onclick = () => {
    places.forEach((l) => l.forEach((o, j) => (j === i ? o.setAttribute('aria-current', 'page') : o.removeAttribute('aria-current'))));
    document.querySelector('.g-topbar-title').textContent = places[1][i].textContent;
  }));
  document.querySelectorAll('#range button').forEach((b) => b.onclick = () => document.querySelectorAll('#range button').forEach((o) => o.setAttribute('aria-pressed', String(o === b))));
  document.getElementById('mode').onclick = () => {
    const root = document.documentElement, dark = root.classList.contains('dark') || (!root.classList.contains('light') && matchMedia('(prefers-color-scheme: dark)').matches);
    root.classList.toggle('dark', !dark); root.classList.toggle('light', dark);
  };
  drawDue(); drawLatest(); drawChart(); addEventListener('resize', drawChart);
</script>
</body>
</html>
```
