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
/* Put the code block of assets/goop-css.md here, whole and unchanged; never trim or approximate it. */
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
            <section class="g-card"><div class="g-card-body"><span class="g-stat-label">Bills unpaid</span><span class="g-stat-value">€2,235</span></div></section>
          </div>

          <section class="g-card">
            <header class="g-card-header"><div><h2 class="g-card-title">Balance by day</h2><p class="g-card-desc">1 to 17 November, against October</p></div></header>
            <div class="g-card-body">
              <div role="img" aria-label="Balance by day: November above October most days, ending near €80,782" style="position:relative;height:240px">
                <svg class="g-chart" viewBox="0 0 100 208" preserveAspectRatio="none" aria-hidden="true" style="position:absolute;left:44px;top:8px;width:calc(100% - 108px);height:208px">
                  <defs><linearGradient id="fill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--chart-1)" stop-opacity=".22"/><stop offset="1" stop-color="var(--chart-1)" stop-opacity="0"/></linearGradient></defs>
                  <path class="grid" vector-effect="non-scaling-stroke" d="M0 208H100"/><path class="grid" vector-effect="non-scaling-stroke" d="M0 156H100"/><path class="grid" vector-effect="non-scaling-stroke" d="M0 104H100"/><path class="grid" vector-effect="non-scaling-stroke" d="M0 52H100"/><path class="grid" vector-effect="non-scaling-stroke" d="M0 0H100"/>
                  <polygon fill="url(#fill)" points="0,74.88 6.25,74.88 12.5,101.92 18.75,97.76 25,91.52 31.25,93.6 37.5,93.6 43.75,87.36 50,87.36 56.25,87.36 62.5,79.04 68.75,81.12 75,81.12 81.25,68.64 87.5,68.64 93.75,70.72 100,39.52 100,208 0,208"/>
                  <polyline class="line s2 dashed" vector-effect="non-scaling-stroke" points="0,87.36 6.25,87.36 12.5,112.32 18.75,110.24 25,106.08 31.25,106.08 37.5,108.16 43.75,99.84 50,101.92 56.25,101.92 62.5,104 68.75,93.6 75,93.6 81.25,95.68 87.5,87.36 93.75,89.44 100,89.44"/>
                  <polyline class="line s1" vector-effect="non-scaling-stroke" points="0,74.88 6.25,74.88 12.5,101.92 18.75,97.76 25,91.52 31.25,93.6 37.5,93.6 43.75,87.36 50,87.36 56.25,87.36 62.5,79.04 68.75,81.12 75,81.12 81.25,68.64 87.5,68.64 93.75,70.72 100,39.52"/>
                </svg>
                <span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:0;width:36px;text-align:right;top:210px">€0</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:0;width:36px;text-align:right;top:158px">€25k</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:0;width:36px;text-align:right;top:106px">€50k</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:0;width:36px;text-align:right;top:54px">€75k</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:0;width:36px;text-align:right;top:2px">€100k</span>
                <span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0);bottom:4px;transform:translateX(-50%)">1</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.0625);bottom:4px;transform:translateX(-50%)">2</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.125);bottom:4px;transform:translateX(-50%)">3</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.1875);bottom:4px;transform:translateX(-50%)">4</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.25);bottom:4px;transform:translateX(-50%)">5</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.3125);bottom:4px;transform:translateX(-50%)">6</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.375);bottom:4px;transform:translateX(-50%)">7</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.4375);bottom:4px;transform:translateX(-50%)">8</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.5);bottom:4px;transform:translateX(-50%)">9</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.5625);bottom:4px;transform:translateX(-50%)">10</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.625);bottom:4px;transform:translateX(-50%)">11</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.6875);bottom:4px;transform:translateX(-50%)">12</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.75);bottom:4px;transform:translateX(-50%)">13</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.8125);bottom:4px;transform:translateX(-50%)">14</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.875);bottom:4px;transform:translateX(-50%)">15</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 0.9375);bottom:4px;transform:translateX(-50%)">16</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(44px + (100% - 108px) * 1);bottom:4px;transform:translateX(-50%)">17</span>
                <span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(100% - 56px);top:41.52px">November</span><span style="position:absolute;color:var(--muted-foreground);font:400 11px/12px var(--font-sans);left:calc(100% - 56px);top:91.44px">October</span>
              </div>
              <div class="g-legend"><span><i class="g-dot" style="background:var(--chart-1)"></i>November</span><span><i class="g-dot" style="background:var(--chart-2);border-radius:2px"></i>October</span></div>
            </div>
          </section>
        </div>

        <div class="g-grid">
          <section class="g-card">
            <header class="g-card-header"><h2 class="g-card-title">Due this week</h2></header>
            <ul class="g-list">
              <li class="g-row"><div class="g-row-main"><span class="g-row-title">Business insurance</span><span class="g-row-desc">Due Wednesday, €612</span></div><button class="g-btn sm">Pay</button></li>
              <li class="g-row"><div class="g-row-main"><span class="g-row-title">Audio storage</span><span class="g-row-desc">Due Thursday, €1,186</span></div><button class="g-btn sm">Pay</button></li>
              <li class="g-row"><div class="g-row-main"><span class="g-row-title">Cloud hosting</span><span class="g-row-desc">Due Friday, €437</span></div><button class="g-btn sm">Pay</button></li>
            </ul>
          </section>
          <section class="g-card">
            <header class="g-card-header"><h2 class="g-card-title">Latest</h2></header>
            <ul class="g-list">
              <li class="g-row"><div class="g-row-main"><span class="g-row-title">Card payments for November</span><span class="g-row-desc">Today</span></div><span class="g-row-end">+€14,863</span></li>
              <li class="g-row"><div class="g-row-main"><span class="g-row-title">Transcription service</span><span class="g-row-desc">Yesterday</span></div><span class="g-row-end">−€6,194</span></li>
              <li class="g-row"><div class="g-row-main"><span class="g-row-title">Eastgate Library paid a year</span><span class="g-row-desc">Monday</span></div><span class="g-row-end">+€1,548</span></li>
              <li class="g-row"><div class="g-row-main"><span class="g-row-title">Train fares</span><span class="g-row-desc">Monday</span></div><span class="g-row-end">−€376</span></li>
            </ul>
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

</body>
</html>
```
