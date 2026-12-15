---
marp: true
theme: default
paginate: true
size: 16:9
lang: pl
title: AI i rynek pracy
style: |
  @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600;700&display=swap');
  :root {
    --bg: #F4F2ED; --card: #FFFFFF; --ink: #111111; --mute: #4A4A4A; --track: #E2E0D9;
    --navy: #14203B; --red: #C4282F; --gold: #E09D3F; --cream: #F4F2ED;
  }
  section {
    --acc: var(--red);
    background: var(--bg); color: var(--ink);
    font-family: 'Space Grotesk', 'Helvetica Neue', sans-serif; font-size: 28px; line-height: 1.35;
    padding: 52px 64px 96px;
    display: flex; flex-direction: column; justify-content: flex-start;
  }
  section.p2 { --acc: var(--navy); }
  /* topic tag, top right: "NN // TEMAT" */
  section::before { display: none !important; }
  section::after { font-family: 'IBM Plex Mono', monospace; font-size: 16px; font-weight: 600; color: var(--ink); right: 64px; bottom: 30px; }

  h1 { font-size: 48px; font-weight: 700; letter-spacing: -0.02em; line-height: 1.1; margin: 0 0 24px; padding: 0 0 18px 0; border-bottom: 3px solid var(--ink); color: var(--ink); text-wrap: balance; }
  h1 em { font-style: normal; color: var(--navy); }
  h1 b, h1 strong { color: var(--red); font-weight: 700; }
  p { margin: 0; text-wrap: pretty; }
  b, strong { font-weight: 700; }
  .muted { color: var(--mute); }
  .center { flex: 1; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; }
  .grow { flex: 1; display: flex; flex-direction: column; justify-content: center; }
  .t { color: var(--navy); } .c { color: var(--red); } .gd { color: var(--gold); }

  /* geometric markers */
  .sh { display: inline-block; flex: none; width: 30px; height: 30px; vertical-align: middle; }
  .sh.ci { border-radius: 50%; background: var(--red); }
  .sh.sq { background: var(--navy); }
  .sh.tr { width: 0; height: 0; border-left: 17px solid transparent; border-right: 17px solid transparent; border-bottom: 30px solid var(--gold); }
  .sh.sq.gd { background: var(--gold); } .sh.tr.w { border-bottom-color: var(--cream); } .sh.ci.w { background: var(--cream); }

  /* data label under title */
  .dl { display: flex; flex-wrap: wrap; gap: 8px 26px; align-items: center; margin: -6px 0 14px; font-family: 'IBM Plex Mono', monospace; font-size: 17px; color: var(--mute); }
  .dl span { display: inline-flex; gap: 8px; align-items: center; }
  .dl b { color: var(--red); font-weight: 600; }
  .dl img { width: 18px; height: 18px; object-fit: contain; }

  section.ph::before { display: none; }
  section.ph h1 { padding-right: 0; }
  /* source footer */
  .src { position: absolute; left: 64px; right: 120px; bottom: 26px; display: block; font-size: 14px; line-height: 1.3; color: #8E8A82; }
  .src::before { content: "Źródło:"; font-family: 'IBM Plex Mono', monospace; font-size: 12px; font-weight: 500; letter-spacing: .04em; text-transform: uppercase; margin-right: 8px; }
  .src img.sl { display: inline-block; height: 15px; width: 15px; object-fit: contain; vertical-align: -2px; margin: 0 5px 0 3px; opacity: .7; }
  .src i { font-style: italic; }
  .credit { position: absolute; left: 64px; right: 64px; bottom: 74px; font-family: 'IBM Plex Mono', monospace; font-size: 13px; color: #8E8A82; }

  /* hero numbers */
  .big { font-size: 190px; font-weight: 700; letter-spacing: -0.05em; line-height: .95; color: var(--navy); }
  .big.c { color: var(--red); }
  .cap { font-size: 36px; font-weight: 600; margin-top: 18px; max-width: 1020px; letter-spacing: -0.01em; text-wrap: balance; line-height: 1.2; }
  .cap2 { font-size: 28px; color: var(--mute); margin-top: 16px; max-width: 1040px; text-wrap: balance; line-height: 1.3; }
  .card p, .facts span, .who, .tl .s, .tl .t, .q2, .vote div, .card .ttl { text-wrap: pretty; }
  .stat .l, .stats3 .l, .card .hd { text-wrap: balance; }
  .stats { display: flex; gap: 70px; justify-content: center; align-items: flex-start; }
  .stats3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0; width: 100%; border-top: 3px solid var(--ink); border-bottom: 3px solid var(--ink); }
  .stats3 > div { padding: 22px 26px; text-align: left; border-left: 3px solid var(--ink); display: flex; flex-direction: column; gap: 6px; }
  .stats3 > div:first-child { border-left: none; }
  .stats3 .n { font-size: 66px; font-weight: 700; letter-spacing: -0.03em; line-height: 1; }
  .stats3 .l { font-size: 23px; line-height: 1.25; }
  .stat { text-align: center; max-width: 420px; display: flex; flex-direction: column; align-items: center; }
  .stat .n { white-space: nowrap; font-size: 104px; font-weight: 700; letter-spacing: -0.04em; line-height: 1; color: var(--navy); }
  .stat .n.c { color: var(--red); } .stat .n.g { color: var(--ink); } .stat .n.sm { font-size: 76px; }
  .stat .l { font-size: 27px; margin-top: 12px; text-wrap: balance; line-height: 1.25; }
  .arrow { font-size: 60px; color: var(--ink); align-self: center; }

  /* chips */
  .chips { display: flex; gap: 12px; justify-content: center; align-items: center; margin-bottom: 24px; flex-wrap: wrap; }
  .chips.left { justify-content: flex-start; }
  .chip { display: inline-flex; align-items: center; gap: 10px; background: var(--card); border: 2px solid var(--ink); padding: 6px 16px 6px 10px; font-size: 20px; font-weight: 600; }
  .chip img { height: 24px; width: 24px; object-fit: contain; }

  /* quote */
  .quote { font-size: 44px; font-weight: 700; line-height: 1.2; letter-spacing: -0.015em; text-wrap: balance; }
  .quote::before { content: "„"; color: var(--red); } .quote::after { content: "”"; color: var(--red); }
  .who { font-size: 23px; color: var(--mute); margin-top: 22px; line-height: 1.35; }
  .who b { color: var(--ink); }

  /* photo split slides */
  .kicker { font-family: 'IBM Plex Mono', monospace; font-size: 19px; font-weight: 500; letter-spacing: .04em; color: var(--mute); margin-bottom: 14px; text-transform: uppercase; }
  .facts { display: flex; flex-direction: column; gap: 18px; margin-top: 6px; }
  .facts div { display: grid; grid-template-columns: 40px 1fr; gap: 14px; align-items: start; font-size: 29px; line-height: 1.3; }
  .facts.xl div { font-size: 34px; }
  .facts img { width: 32px; height: 32px; margin-top: 1px; }
  .pull { font-size: 72px; font-weight: 700; letter-spacing: -0.03em; line-height: 1; color: var(--red); }
  .pull.t { color: var(--navy); }
  .pull small { display: block; font-size: 23px; font-weight: 500; letter-spacing: 0; color: var(--ink); margin-top: 8px; line-height: 1.3; }

  /* horizontal bars (design: bordered track) */
  .hbar { display: grid; grid-template-columns: 34px 330px 1fr 110px; gap: 16px 18px; align-items: center; margin-top: 8px; }
  .hbar img { height: 30px; width: 30px; object-fit: contain; }
  .hbar .nm { font-size: 24px; font-weight: 700; line-height: 1.15; }
  .hbar .nm small { display: block; font-size: 17px; font-weight: 500; color: var(--mute); }
  .hbar .b { height: 40px; background: var(--track); border: 2px solid var(--ink); box-sizing: border-box; }
  .hbar .b i { display: block; height: 100%; background: var(--navy); }
  .hbar .b i.c { background: var(--red); } .hbar .b i.g { background: var(--gold); }
  .hbar .v { font-size: 26px; font-weight: 700; white-space: nowrap; text-align: right; }
  .hbar.tight { gap: 9px 18px; } .hbar.tight .b { height: 32px; } .hbar.tight .nm { font-size: 22px; } .hbar.tight .v { font-size: 23px; }
  .hbar.noimg { grid-template-columns: 330px 1fr 110px; }

  /* column chart */
  .colchart { flex: 1; display: grid; grid-template-columns: repeat(var(--n), 1fr); gap: 34px; padding: 0 30px; margin-bottom: 4px; }
  .cc { display: flex; flex-direction: column; text-align: center; }
  .cc .area { flex: 1; display: flex; flex-direction: column; justify-content: flex-end; padding-top: 54px; border-bottom: 3px solid var(--ink); }
  .cc .bar { position: relative; background: var(--navy); border: 2px solid var(--ink); border-bottom: none; box-sizing: border-box; }
  .cc .bar.c { background: var(--red); } .cc .bar.g { background: var(--gold); }
  .cc .bar.h { background: repeating-linear-gradient(45deg, var(--red) 0 4px, var(--track) 4px 11px); }
  .cc .val { position: absolute; left: -24px; right: -24px; top: -46px; font-size: 32px; font-weight: 700; letter-spacing: -0.02em; }
  .cc .nm { font-size: 23px; font-weight: 700; margin-top: 10px; line-height: 1.2; }
  .cc .dt { font-size: 18px; color: var(--mute); margin-top: 3px; line-height: 1.2; }

  /* dumbbell */
  .dmb { display: grid; grid-template-columns: 190px 1fr; gap: 22px 24px; align-items: center; margin-top: 10px; }
  .dmb .nm { font-size: 24px; font-weight: 700; text-align: right; }
  .dmb .track { position: relative; height: 36px; background: linear-gradient(90deg, transparent calc(var(--a) * 1%), var(--ink) calc(var(--a) * 1%) calc(var(--b) * 1%), transparent calc(var(--b) * 1%)); background-size: 100% 4px; background-position: 0 50%; background-repeat: no-repeat; border-bottom: 1px dashed #BDB8AE; }
  .dmb .d1, .dmb .d2 { position: absolute; top: 50%; width: 24px; height: 24px; margin: -12px 0 0 -12px; border-radius: 50%; border: 2px solid var(--ink); box-sizing: border-box; }
  .dmb .d1 { left: calc(var(--a) * 1%); background: var(--gold); } .dmb .d2 { left: calc(var(--b) * 1%); background: var(--red); }
  .dmb .l1, .dmb .l2 { position: absolute; top: 50%; transform: translateY(-50%); font-size: 22px; font-weight: 700; }
  .dmb .l1 { right: calc(100% - var(--a) * 1% + 20px); color: var(--mute); } .dmb .l2 { left: calc(var(--b) * 1% + 20px); color: var(--red); }

  /* 100% share bars */
  .share { display: grid; grid-template-columns: 230px 1fr; gap: 30px 24px; align-items: center; margin-top: 16px; }
  .share .nm { font-size: 25px; font-weight: 700; text-align: right; line-height: 1.15; } .share .nm small { display: block; font-size: 18px; color: var(--mute); font-weight: 500; }
  .share .bar { display: flex; height: 84px; border: 2px solid var(--ink); }
  .share .bar div { display: flex; align-items: center; padding: 0 22px; font-size: 29px; font-weight: 700; color: var(--cream); }
  .share .bar .w { background: var(--navy); } .share .bar .k { background: var(--track); color: var(--ink); justify-content: flex-end; border-left: 2px solid var(--ink); }
  .share .bar .w.c { background: var(--red); }

  /* cards (flat, black border) */
  .cards { display: grid; grid-template-columns: repeat(var(--n, 3), 1fr); gap: 26px; margin-top: 12px; }
  .card { background: var(--card); border: 2px solid var(--ink); padding: 24px 26px; display: flex; flex-direction: column; }
  .card .hd { display: flex; align-items: center; gap: 10px; font-family: 'IBM Plex Mono', monospace; font-size: 17px; font-weight: 500; color: var(--mute); margin-bottom: 12px; text-transform: uppercase; letter-spacing: .02em; line-height: 1.2; }
  .card .hd img { width: 24px; height: 24px; object-fit: contain; flex: none; }
  .card .n { font-size: 68px; font-weight: 700; letter-spacing: -0.03em; line-height: 1; color: var(--navy); margin-bottom: 10px; }
  .card .n.c { color: var(--red); }
  .card p { font-size: 27px; line-height: 1.3; }
  .card .ttl { font-size: 29px; font-weight: 700; line-height: 1.15; margin-bottom: 10px; }
  .card.top-t { border-top: 10px solid var(--navy); } .card.top-c { border-top: 10px solid var(--red); } .card.top-g { border-top: 10px solid var(--gold); }
  .card.dk { background: var(--navy); color: var(--cream); } .card.dk .hd, .card.dk .muted { color: #C9CCD6; }
  .card .muted { color: var(--mute); }
  .cards.lg .card p { font-size: 27px; } .cards.lg .card { padding: 22px 26px; } .cards.lg .card .hd { font-size: 18px; }
  .card .stat { text-align: left; align-items: flex-start; }
  .card .stat .l { text-wrap: pretty; }
  section .grow > .cards { margin-top: 0; }

  /* timeline (design: colored top bars) */
  .tl { display: grid; grid-template-columns: repeat(var(--n), 1fr); gap: 30px; margin-top: 26px; }
  .tl > div { border-top: 8px solid var(--red); padding-top: 16px; }
  .tl > div:nth-child(2) { border-top-color: var(--gold); } .tl > div:nth-child(3) { border-top-color: var(--navy); } .tl > div:nth-child(4) { border-top-color: var(--ink); }
  .tl .y { font-family: 'IBM Plex Mono', monospace; font-size: 20px; font-weight: 500; color: var(--red); margin-bottom: 8px; }
  .tl > div:nth-child(2) .y { color: #B5711C; }
  .tl .d { display: none; }
  .tl .t { font-size: 27px; font-weight: 700; line-height: 1.15; }
  .tl .s { font-size: 22px; color: var(--mute); margin-top: 8px; line-height: 1.3; }

  /* navy slides: questions, dividers, title */
  section.q, section.divider, section.title { background: var(--navy); color: var(--cream); }
  section.q::before, section.divider::before, section.title::before { display: none; }
  section.q { justify-content: center; padding: 60px 110px 96px; }
  section.q::after { color: #8D93A5; }
  section.q .lab { display: flex; align-items: center; gap: 16px; font-family: 'IBM Plex Mono', monospace; font-size: 21px; font-weight: 500; letter-spacing: .06em; color: var(--gold); margin-bottom: 36px; }
  section.q .lab .sh { width: 26px; height: 26px; } section.q .lab .sh.tr { width: 0; height: 0; border-left-width: 15px; border-right-width: 15px; border-bottom-width: 26px; }
  section.q h1 { font-weight: 700; font-size: 66px; text-wrap: balance; line-height: 1.12; color: var(--cream); letter-spacing: -0.02em; max-width: 1080px; border: none; padding: 0; margin-bottom: 10px; }
  section.q h1 em { color: var(--gold); font-style: normal; }
  section.q .q2 { font-size: 34px; color: #D3D6DF; margin-top: 30px; max-width: 1040px; line-height: 1.3; padding-left: 22px; border-left: 6px solid var(--red); }
  .vote { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-top: 30px; }
  .vote div { border: 2px solid var(--cream); padding: 18px 22px; font-size: 28px; color: var(--cream); line-height: 1.25; }
  .vote b { display: block; font-family: 'IBM Plex Mono', monospace; font-size: 34px; color: var(--gold); margin-bottom: 6px; }

  section.title { padding: 0; flex-direction: row; }
  section.title::after { display: none; }
  section.title .l { flex: 1; padding: 64px 64px 56px 72px; display: flex; flex-direction: column; justify-content: space-between; }
  section.title .r { width: 420px; display: grid; grid-template-rows: 1fr 1fr 1fr; border-left: 3px solid #0B1224; }
  section.title .r div { display: flex; align-items: center; justify-content: center; border-bottom: 3px solid #0B1224; }
  section.title .r div:last-child { border-bottom: none; }
  section.title .meta, section.title .foot { font-family: 'IBM Plex Mono', monospace; font-size: 21px; letter-spacing: .06em; text-transform: uppercase; }
  section.title .meta { color: var(--gold); } section.title .foot { color: #A7AEC0; line-height: 1.6; }
  section.title h1 { color: var(--cream); font-size: 104px; font-weight: 700; letter-spacing: -0.03em; line-height: .98; border: none; padding: 0; margin: 0 0 30px; text-transform: uppercase; }
  section.title p { color: #C9CCD6; font-size: 30px; font-weight: 500; line-height: 1.3; max-width: 640px; }
  .bigsh { width: 130px; height: 130px; }
  .bigsh.ci { border-radius: 50%; background: var(--cream); } .bigsh.sq { background: var(--navy); }
  .bigsh.tr { width: 0; height: 0; border-left: 72px solid transparent; border-right: 72px solid transparent; border-bottom: 124px solid var(--red); }

  section.divider { justify-content: center; padding: 60px 110px; }
  section.divider::after { display: none; }
  section.divider .num { font-family: 'IBM Plex Mono', monospace; font-size: 22px; font-weight: 500; letter-spacing: .06em; color: var(--gold); margin-bottom: 20px; }
  section.divider h1 { color: var(--cream); font-size: 84px; font-weight: 700; letter-spacing: -0.03em; line-height: 1.02; max-width: 960px; border: none; padding: 0; margin: 0 0 12px; }
  section.divider p { color: #C9CCD6; font-size: 30px; margin-top: 6px; }
  section.divider .agenda { display: flex; gap: 16px; margin-top: 44px; flex-wrap: wrap; }
  section.divider .agenda span { display: inline-flex; align-items: center; gap: 10px; border: 2px solid var(--cream); padding: 9px 18px 9px 14px; font-size: 22px; color: var(--cream); }
  section.divider .agenda img { width: 24px; height: 24px; }
  section.divider .host { position: absolute; bottom: 48px; left: 110px; font-family: 'IBM Plex Mono', monospace; font-size: 20px; color: #A7AEC0; display: flex; align-items: center; gap: 12px; text-transform: uppercase; }
  section.divider .shapes { position: absolute; right: 110px; top: 50%; transform: translateY(-50%); display: flex; flex-direction: column; gap: 34px; align-items: center; }

  section.end { background: var(--navy); color: var(--cream); justify-content: center; align-items: center; text-align: center; }
  section.end::before, section.end::after { display: none; }
  section.end .shapes { display: flex; gap: 20px; justify-content: center; align-items: center; margin-bottom: 34px; }
  section.end h1 { color: var(--cream); font-size: 76px; border: none; padding: 0; margin: 0 0 20px; }
  section.end h1 em { color: var(--gold); }
  section.end .foot { font-family: 'IBM Plex Mono', monospace; font-size: 22px; letter-spacing: .06em; color: var(--gold); text-transform: uppercase; }

  /* sources list */
  section.refs { font-size: 15px; line-height: 1.33; padding: 44px 56px 40px; }
  section.refs h1 { font-size: 36px; margin-bottom: 12px; padding-bottom: 10px; }
  section.refs ol { margin: 0; padding-left: 26px; columns: 2; column-gap: 40px; }
  section.refs li { margin-bottom: 3px; break-inside: avoid; }
  section.refs p { font-size: 14px; margin-top: 8px; }
  section.divider .bigsh { width: 96px; height: 96px; }
  section.divider { background: var(--ink); }
  .jv { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border-top: 3px solid var(--ink); border-bottom: 3px solid var(--ink); }
  .jvc { padding: 26px 30px 28px; border-left: 3px solid var(--ink); display: flex; flex-direction: column; gap: 14px; }
  .jvc:first-child { border-left: none; padding-left: 0; }
  .jvc .hd { display: flex; align-items: center; gap: 10px; font-family: 'IBM Plex Mono', monospace; font-size: 18px; font-weight: 500; color: var(--mute); text-transform: uppercase; letter-spacing: .03em; }
  .jvc .hd img { width: 24px; height: 24px; object-fit: contain; }
  .jvc .big2 { font-size: 120px; font-weight: 700; letter-spacing: -0.05em; line-height: .9; }
  .jvc .qt { font-size: 40px; font-weight: 700; line-height: 1.1; letter-spacing: -0.015em; flex: 1; text-wrap: balance; }
  .jvc .qt:not(.nq)::before { content: "„"; color: var(--red); } .jvc .qt:not(.nq)::after { content: "”"; color: var(--red); }
  .jvc .big2 + p { flex: 1; }
  .jvc p { font-size: 25px; line-height: 1.25; color: var(--mute); }
  .jvc p b { color: var(--ink); }
  section.divider p { color: #B8B4AC; }
  section.divider .bigsh.tr { width: 0; height: 0; border-left: 54px solid transparent; border-right: 54px solid transparent; border-bottom: 94px solid var(--cream); }
  :root { --t: #14203B; --c: #C4282F; --sand: #E09D3F; --line: #E2E0D9; --csoft: #E2E0D9; --tsoft: #E2E0D9; }
---

<!-- _class: title -->
<!-- _paginate: false -->

<div class="l"><div class="meta">AI i&nbsp;społeczeństwo · XII 2026</div><div>

# AI i&nbsp;rynek pracy

<p>Kto traci, kto zyskuje<br>i&nbsp;kto o&nbsp;tym decyduje?</p>

</div><div class="foot">Dane: stan na 13.12.2026</div></div><div class="r"><div style="background:var(--red)"><i class="bigsh ci"></i></div><div style="background:var(--gold)"><i class="bigsh sq"></i></div><div style="background:var(--cream)"><i class="bigsh tr"></i></div></div>

---

<!-- _class: t-dane -->

# Dwie prawdy o&nbsp;2026 roku

<div class="center">
<div class="stats" style="gap:90px">
<div class="stat" style="max-width:450px"><div class="chips"><span class="chip"><img src="img/logos/fav_challengergray_com.png">Challenger, Gray &amp; Christmas</span></div><div class="n c">142&nbsp;393</div><div class="l">zwolnień w&nbsp;USA w&nbsp;2026&nbsp;r.<br>firmy uzasadniły <b>AI</b></div></div>
<div class="stat" style="max-width:450px"><div class="chips"><span class="chip"><img src="img/logos/anthropic.svg">Anthropic</span></div><div class="n">≈ 0</div><div class="l">wzrostu bezrobocia w&nbsp;zawodach<br><b>najbardziej narażonych</b> na AI</div></div>
</div>
<div class="cap2" style="margin-top:44px">Obie liczby są prawdziwe. Jak to możliwe?</div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_challengergray_com.png">Challenger Report, listopad 2026 (3.12.2026), dane I–XI 2026 · <img class="sl" src="img/logos/anthropic.svg">M. Massenkoff, P. McCrory, „Labor market impacts of AI: A&nbsp;new measure and early evidence”, Anthropic, 5.03.2026</div>

<!--
- Challenger liczy zapowiedzi zwolnień, w których firma sama podała AI jako powód. To deklaracje, nie udowodniona przyczyna.
- Anthropic porównał bezrobocie w zawodach mocno i słabo „pokrytych” przez AI. Różnica mała i nieistotna statystycznie.
- Nikt nie kłamie: każde badanie mierzy co innego.
-->

---

<!-- _class: divider -->

<div class="shapes"><i class="bigsh ci" style="background:var(--red)"></i><i class="bigsh sq" style="background:var(--gold)"></i><i class="bigsh tr"></i></div>

# Czy AI już zabiera pracę?

<p>200 lat historii i&nbsp;dane z&nbsp;tego roku</p>

<div class="agenda"><span><img src="img/icons/history-w.svg">Lekcje historii</span><span><img src="img/icons/chart-line-w.svg">Dane 2026</span><span><img src="img/icons/user-x-w.svg">Zwolnienia „przez AI”</span></div>

---

<!-- _class: t-hist ph -->

![bg left:34%](img/photos/keynes.jpg)

<div class="grow">
<div class="quote" style="font-size:50px">Cierpimy na nową chorobę: <span class="c">technologiczne bezrobocie</span>.</div>
<div class="who" style="font-size:27px"><b>John Maynard Keynes, 1930.</b><br>Przewidział też, że ok.&nbsp;2030&nbsp;r. będziemy pracować <b>15&nbsp;godzin tygodniowo</b>.</div>
</div>

<div class="credit">Fot.: J.M. Keynes, 1933 · domena publiczna, Wikimedia Commons</div>

<div class="src">J.M. Keynes, „Economic Possibilities for our Grandchildren” (1930), tłum. własne</div>

<!--
- Keynes nie wymyślił terminu, tylko go spopularyzował: technologia oszczędza pracę szybciej, niż znajdujemy dla niej nowe zastosowania.
- Uważał to za problem przejściowy; przewidywał, że będziemy 4–8× bogatsi.
- Dobrobyt się sprawdził, krótszy tydzień pracy nie. Wybraliśmy konsumpcję zamiast wolnego czasu.
-->

---

<!-- _class: t-hist ph -->

![bg left:44%](img/photos/operators.jpg)

<div class="kicker">USA · 1920–1940</div>

# Telefonistki: historyczny odpowiednik AI

<div class="facts">
<div><img src="img/icons/trending-down-c.svg"><span>Automatyczne centrale: młodych telefonistek <b>−50–80%</b></span></div>
<div><img src="img/icons/users-t.svg"><span>Kolejne roczniki: <b>bez strat</b>, praca w&nbsp;biurach</span></div>
<div><img src="img/icons/user-x-c.svg"><span>Już zatrudnione: <b>gorsza praca</b> lub jej brak</span></div>
</div>

<div class="credit">Fot.: centrala Bell System · U.S. National Archives, bez ograniczeń, Wikimedia Commons</div>

<div class="src"><img class="sl" src="img/logos/fav_qje.png">J. Feigenbaum, D. Gross, „Answering the Call of Automation”, <i>Quarterly Journal of Economics</i> 139(3), 2024</div>

<!--
- Feigenbaum & Gross, QJE 2024.
- Częsty zawód „na start” dla młodych kobiet; centrale automatyzowano miasto po mieście, więc powstał naturalny eksperyment.
- Ten sam wzór co w 2026: tracą nie nowi, tylko ci, którzy już pracują… albo juniorzy, których nikt nie przyjmie.
-->

---

<!-- _class: t-hist ph -->

![bg left:36%](img/photos/hinton.jpg)

<div class="kicker">Prognoza vs&nbsp;rzeczywistość</div>

# „Przestańcie szkolić radiologów”

<div class="facts" style="gap:20px">
<div><img src="img/icons/calendar-m.svg"><span><b>2016</b> · Hinton: za 5&nbsp;lat AI przewyższy radiologów</span></div>
<div><img src="img/icons/trending-up-t.svg"><span><b>2025</b> · niedobór radiologów, średnia pensja <b>571&nbsp;tys.&nbsp;$</b></span></div>
<div><img src="img/icons/quote-c.svg"><span><b>2026</b> · Hinton przyznaje: pomylił się <b>co do tempa</b></span></div>
</div>

<div class="credit">Fot.: G. Hinton, Collision 2023 · Ramsey Cardy / Sportsfile, CC BY 2.0, Wikimedia Commons</div>

<div class="src"><img class="sl" src="img/logos/fav_fortune_com.png">Fortune, „AI godfather said radiologists would be obsolete…” (2025) oraz Fortune (4.05.2026); G. Hinton, wystąpienie w&nbsp;Toronto (2016)</div>

<!--
- Hinton: noblista 2024. Pensja 571 tys. $ wg Medscape (2025), za Fortune.
- Wyjaśnienie: paradoks Jevonsa, czyli tańsza i szybsza diagnostyka = więcej badań.
- Radiolog to też konsultacje, zabiegi i odpowiedzialność prawna.
- Hinton dziś: pomylił się co do tempa, ale kierunek uważa za słuszny.
-->

---
<!-- _class: t-hist -->

# Paradoks Jevonsa: <b>taniej znaczy więcej</b>

<div class="grow">
<div class="jv">
<div class="jvc"><div class="hd"><img src="img/icons/flame-g.svg">1865 · Jevons</div><div class="big2 gd">×8</div><p>węgla, choć silniki <b>10×</b> oszczędniejsze</p></div>
<div class="jvc"><div class="hd"><img src="img/logos/microsoft_icon.png">2025 · Nadella</div><div class="qt">Jevons paradox strikes again!</div><p>tańsze AI → <b>więcej</b> AI</p></div>
<div class="jvc"><div class="hd"><img src="img/icons/scale-c.svg">2026 · praca</div><div class="qt nq">Tańszy prawnik → <span class="c">więcej</span> prawników?</div><p>Pomocy księgowych i&nbsp;tak ubyło.</p></div>
</div>
<div class="cap2" style="margin-top:36px">Efektywność ≠ mniej pracy. Pytanie: <b class="c">czyjej</b>?</div>
</div>

<div class="src">W.S. Jevons, <i>The Coal Question</i> (1865) · <img class="sl" src="img/logos/microsoft_icon.png">S. Nadella, wpis na X/LinkedIn (26–27.01.2025), za: Fortune, GeekWire · <img class="sl" src="img/logos/fav_fortune_com.png">Fortune, T. Slok (Apollo) o&nbsp;„Jevons employment effect” (28.04.2026)</div>

<!--
- Jevons: Watt podniósł wydajność silnika, węgiel stał się opłacalny w nowych branżach, więc zużycie wzrosło, a nie spadło. Populacja w tym czasie tylko się podwoiła.
- Warunek: paradoks działa, gdy popyt jest elastyczny, czyli niższa cena mocno zwiększa zakupy.
- Radiologia: tańsza i szybsza diagnostyka = więcej badań = więcej pracy dla radiologów.
- Slok (główny ekonomista Apollo): tańsze usługi prawne, księgowe i doradcze rozszerzą rynek, więc firm i pracowników będzie więcej.
- Kontra: przy komputerach liczba pomocy księgowych spadła, mimo że rynek usług księgowych urósł. Zyskali lepiej wykwalifikowani, nie początkujący.
- Nadella pisał to w dniu, w którym akcje Microsoftu spadły o 3,8%, a Nvidii o kilkanaście procent.
-->

---

<!-- _class: q t-hist -->

<div class="lab"><i class="sh ci"></i><i class="sh sq gd"></i><i class="sh tr w"></i></div>

# Każda dotychczasowa panika była przesadzona. <em>Tym razem też?</em>

<div class="q2">Czy „rynek się dostosuje” pocieszyłoby telefonistkę z&nbsp;1925&nbsp;r.?</div>

<!--
- Za „tym razem inaczej”: AI jest ogólna, a nie jedną maszyną do jednego zadania, i rozwija się bardzo szybko.
- Przeciw: każda generacja tak myślała (1811, 1930, 1964, Hinton 2016).
- Keynes: „w długim okresie wszyscy jesteśmy martwi”.
-->

---

<!-- _class: t-dane -->

# Polska: <b>5,1 mln</b> miejsc pracy narażonych na GenAI

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>VI 2025</b></span><span><img src="img/icons/globe-m.svg">Polska, 427 zawodów (ISCO-08)</span><span><img src="img/icons/database-m.svg">NASK + ILO</span><span><img src="img/icons/percent-m.svg">% pracujących w&nbsp;zawodach narażonych na GenAI</span></div>

<div class="grow">
<div class="hbar noimg" style="grid-template-columns: 300px 1fr 96px; gap:26px 18px">
<span class="nm">Wszyscy pracujący<small>ok.&nbsp;5,1 mln stanowisk</small></span><div class="b" style="height:54px"><i style="width:30%"></i></div><span class="v">30%</span>
<span class="nm">Kobiety</span><div class="b" style="height:54px"><i class="c" style="width:39%"></i></div><span class="v">39%</span>
<span class="nm">Mężczyźni</span><div class="b" style="height:54px"><i class="g" style="width:23%"></i></div><span class="v">23%</span>
</div>
<div class="cap2" style="margin-top:34px; text-align:left; max-width:none">Najbardziej narażona jest praca biurowa.<br>Indeks mierzy <b>zadania</b>, które AI może przejąć, a&nbsp;nie zwolnienia.</div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_nask_pl.png">NASK, ILO, „Generatywna sztuczna inteligencja a&nbsp;polski rynek pracy” (VI 2025), nask.pl; badanie CAWI n&nbsp;=&nbsp;3200 + wywiady</div>

<!--
- Najwyższy stopień narażenia: ok. 4,9% pracujących.
- Różnica płci wynika ze struktury zawodów (administracja, biuro, finanse).
- Z tego samego badania: utraty pracy boi się ok. 25% kobiet i 22% mężczyzn.
-->

---

<!-- _class: t-dane -->

# Zawody najbliższe AI: <b>tłumacze na czele</b>

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>I–IX 2024</b></span><span><img src="img/icons/database-m.svg">200 tys. rozmów z&nbsp;Bing Copilot</span><span><img src="img/icons/percent-m.svg">„AI applicability”: jaką część zadań zawodu AI realnie wykonuje lub wspiera (0–1)</span></div>

<div class="hbar noimg tight" style="grid-template-columns: 380px 1fr 70px; margin-top:4px">
<span class="nm">Tłumacze ustni i&nbsp;pisemni</span><div class="b"><i class="c" style="width:98%"></i></div><span class="v">0,49</span>
<span class="nm">Historycy</span><div class="b"><i style="width:96%"></i></div><span class="v">0,48</span>
<span class="nm">Stewardzi / stewardesy</span><div class="b"><i style="width:94%"></i></div><span class="v">0,47</span>
<span class="nm">Przedstawiciele handlowi</span><div class="b"><i style="width:92%"></i></div><span class="v">0,46</span>
<span class="nm">Pisarze i&nbsp;autorzy</span><div class="b"><i style="width:90%"></i></div><span class="v">0,45</span>
<span class="nm">Konsultanci obsługi klienta</span><div class="b"><i style="width:88%"></i></div><span class="v">0,44</span>
<span class="nm">Programiści obrabiarek CNC</span><div class="b"><i style="width:88%"></i></div><span class="v">0,44</span>
<span class="nm">Telefoniści</span><div class="b"><i style="width:84%"></i></div><span class="v">0,42</span>
<span class="nm">Kasjerzy biletowi, agenci podróży</span><div class="b"><i style="width:82%"></i></div><span class="v">0,41</span>
<span class="nm">Spikerzy radiowi i&nbsp;DJ-e</span><div class="b"><i style="width:82%"></i></div><span class="v">0,41</span>
</div>

<div class="src"><img class="sl" src="img/logos/microsoft_icon.png">K. Tomlinson i&nbsp;in. (Microsoft Research), „Working with AI: Measuring the Applicability of Generative AI to Occupations”, arXiv:2507.07935 (VII 2025)</div>

<!--
- Badanie Microsoftu. Wskaźnik łączy: jak często zadanie pojawia się w rozmowach, jak dobrze AI je wykonuje i jaką część zawodu obejmuje.
- Oś kończy się na 0,5, więc słupki wyglądają na długie.
- Najmniej narażeni: praca fizyczna z ludźmi (pomoc pielęgniarska, masażyści).
-->

---

<!-- _class: t-dane -->

# Młodzi w&nbsp;zawodach narażonych na AI:<br><b>luka rośnie</b>

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>dane do VI 2026</b></span><span><img src="img/icons/database-m.svg">payroll ADP, miliony pracowników w&nbsp;USA</span><span><img src="img/icons/users-m.svg">22–25 lat vs&nbsp;starsi</span></div>

<div class="grow">
<div class="hbar noimg" style="grid-template-columns: 330px 1fr 110px; gap:22px 18px">
<span class="nm">22–25 lat · 2025<small>dane do VII 2025</small></span><div class="b" style="height:52px"><i class="g" style="width:60%"></i></div><span class="v">−15%</span>
<span class="nm">22–25 lat · 2026<small>dane do VI 2026</small></span><div class="b" style="height:52px"><i class="c" style="width:76%"></i></div><span class="v c">−19%</span>
<span class="nm">Doświadczeni<small>te same zawody</small></span><div class="b" style="height:52px"><i style="width:1.5%"></i></div><span class="v">≈ 0</span>
</div>
<div class="cap2" style="margin-top:34px;text-align:left; max-width:none">Zmiana zatrudnienia od końca 2022&nbsp;r. względem rówieśników w&nbsp;zawodach mało narażonych.<br>Spadki tam, gdzie AI <b>zastępuje</b>, a&nbsp;nie wspomaga.</div>
</div>

<div class="src"><img class="sl" src="img/logos/stanford.png">E. Brynjolfsson, B. Chandar, R. Chen, „Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of AI”, Stanford Digital Economy Lab (VIII 2025, rew. 12.08.2026)</div>

<!--
- Stanford, Brynjolfsson i in., „Canaries in the Coal Mine”: młodzi jako pierwszy sygnał zmian.
- Mechanizm: głównie mniej przyjęć młodych, a nie więcej zwolnień.
- Stopy procentowe, praca zdalna ani boom/krach w tech nie tłumaczą tego wzoru.
- To dane opisowe, nie dowód przyczynowy. Pierwsza wersja pracy (2025) podawała −13%, liczone inaczej.
-->

---

<!-- _class: q t-dane -->

<div class="lab"><i class="sh ci"></i><i class="sh sq gd"></i><i class="sh tr w"></i></div>

# Dziś bez juniorów. <em>Skąd za 10 lat seniorzy?</em>

<div class="q2">Czy państwo powinno dopłacać do zatrudniania absolwentów?</div>

<!--
- Junior to inwestycja w przyszłego seniora. Jeśli każda firma na nich oszczędza, tracą wszyscy (tragedia wspólnego pastwiska).
- Kontra: AI-mentor może skrócić drogę do seniora; dopłaty mogą sztucznie utrzymywać zbędne etaty.
-->

---

<!-- _class: t-zw ph -->

![bg left:38%](img/photos/dorsey.jpg)

<div class="kicker">Block (Square, Cash App) · II 2026</div>

<div class="quote" style="font-size:42px">Nie robimy tego, bo mamy kłopoty. Nasz biznes jest silny.</div>
<div class="who" style="margin-top:12px"><b>Jack Dorsey</b>, wpis na X do pracowników</div>

<div class="stats" style="margin-top:36px; gap:44px; justify-content:flex-start">
<div class="stat" style="align-items:flex-start;text-align:left"><div class="n c sm">−40%</div><div class="l">ok.&nbsp;4&nbsp;000 osób</div></div>
<div class="stat" style="align-items:flex-start;text-align:left"><div class="n sm">+20%</div><div class="l">akcje po sesji</div></div>
</div>

<div class="credit">Fot.: J. Dorsey · Steve Jurvetson, CC BY 2.0, Wikimedia Commons</div>

<div class="src"><img class="sl" src="img/logos/fav_fortune_com.png">Fortune (27.02.2026); The Register (27.02.2026); J. Dorsey, wpis na X (26.02.2026), tłum. własne</div>

<!--
- Z ok. 10 tys. do niecałych 6 tys. pracowników.
- Dorsey: narzędzia AI + mniejsze zespoły zmieniają sposób pracy. Przyznał też, że firma przezatrudniła w COVID.
- Analitycy: nie wiadomo, jak konkretnie AI zastąpiło te role.
-->

---

<!-- _class: t-zw -->

<div class="center">
<div class="chips"><span class="chip"><img src="img/logos/fav_resume_org.png">Resume.org · 1&nbsp;000 menedżerów</span></div>
<div class="big c">59%</div>
<div class="cap">firm przedstawia zwolnienia jako efekt AI,<br>bo to <span class="c">lepiej brzmi</span> dla inwestorów</div>
<div class="cap2">To <b>AI-washing</b>. Przyznaje to nawet Sam Altman.</div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_resume_org.png">Resume.org, ankieta 1000 menedżerów rekrutacji w&nbsp;USA (XII 2025, publ. 6.01.2026) · Oxford Economics (I&nbsp;2026) · <img class="sl" src="img/logos/fav_challengergray_com.png">Challenger (2026) o&nbsp;„AI-washingu”</div>

<!--
- AI-washing: obwinianie AI za zwolnienia, które i tak by nastąpiły.
- Ankieta serwisu z CV (XII 2025), nie badanie naukowe, ale dobrze pokazuje motywację.
- Oxford Economics: firmy nie zastępują ludzi AI na dużą skalę.
-->

---

<!-- _class: t-zw ph -->

![bg left:34%](img/photos/siemiatkowski.jpg)

<div class="kicker">Klarna · szwedzki fintech</div>

# Zwrot akcji: „poszliśmy za daleko”

<div class="tl" style="--n:2; margin-top:26px">
<div><div class="y">II 2024</div><div class="d"></div><div class="t">Chatbot robi pracę 700 konsultantów</div><div class="s">Firma wstrzymuje rekrutację</div></div>
<div><div class="y">V 2025</div><div class="d" style="background:var(--c)"></div><div class="t">Wracają ludzie</div><div class="s">CEO: liczył się tylko koszt, efekt to „niższa jakość”</div></div>
</div>

<div class="cap2" style="margin-top:38px">AI wciąż obsługuje 2/3 czatów, ale klient znów może rozmawiać z&nbsp;człowiekiem.</div>

<div class="credit">Fot.: S. Siemiatkowski, 2019 · TechCrunch, CC BY 2.0, Wikimedia Commons</div>

<div class="src"><img class="sl" src="img/logos/klarna.svg">Klarna, komunikat prasowy (27.02.2024); <img class="sl" src="img/logos/fav_bloomberg_com.png">Bloomberg, wywiad z&nbsp;S. Siemiatkowskim (8.05.2025); CMSWire (2025)</div>

<!--
- CEO Siemiatkowski w wywiadzie dla Bloomberga.
- Ludzie wrócili w „modelu Ubera”: zdalni konsultanci na zlecenie.
-->

---

<!-- _class: q t-zw -->

<div class="lab"><i class="sh ci"></i><i class="sh sq gd"></i><i class="sh tr w"></i></div>

# Czy podjęlibyście decyzję o&nbsp;zwolnieniu ludzi z&nbsp;firmy (jako zarząd), <em>jeżeli AI bardzo skutecznie by ich zastępowało?</em>

<!--
- Za: obowiązek wobec właścicieli; lepiej ciąć teraz niż upaść później (Kodak).
- Przeciw: AI-washing, ludzie jako koszt, umowa społeczna.
- Klarna: oszczędność na ludziach okazała się kosztem jakości; powrót też kosztuje (rekrutacja, utracona wiedza).
- Akcje Block po ogłoszeniu: +20%, więc rynek nagradza cięcia niezależnie od efektu.
-->

---

<!-- _class: divider p2 -->

<div class="shapes"><i class="bigsh ci" style="background:var(--red)"></i><i class="bigsh sq" style="background:var(--gold)"></i><i class="bigsh tr"></i></div>

# Kto wygrywa, kto przegrywa i&nbsp;co dalej?

<p>Od aktorów, przez robotaksówki, po pieniądze i&nbsp;politykę</p>

<div class="agenda"><span><img src="img/icons/mic-vocal-w.svg">Twarz i&nbsp;głos</span><span><img src="img/icons/hard-hat-w.svg">Praca fizyczna</span><span><img src="img/icons/coins-w.svg">Kto zgarnia zyski</span><span><img src="img/icons/landmark-w.svg">Co z&nbsp;tym zrobić</span></div>

---

<!-- _class: p2 t-twor ph -->

![bg left:32%](img/photos/szymborska.jpg)

<div class="kicker">Off Radio Kraków · 2024</div>

# Radio zwalnia dziennikarzy.<br>AI „rozmawia” z&nbsp;Szymborską.

<div class="facts" style="margin-top:6px">
<div><img src="img/icons/radio-c.svg"><span><b>X 2024</b>: audycje prowadzą 3&nbsp;postacie AI</span></div>
<div><img src="img/icons/mic-c.svg"><span>„Wywiad” z&nbsp;noblistką zmarłą w&nbsp;2012&nbsp;r.</span></div>
<div><img src="img/icons/door-closed-t.svg"><span>Po <b>tygodniu</b> koniec „eksperymentu”</span></div>
</div>

<div class="credit">Fot.: W. Szymborska, 2009 · Mariusz Kubik, CC BY 3.0, Wikimedia Commons</div>

<div class="src"><img class="sl" src="img/logos/fav_oko_press.png">OKO.press (X 2024); PAP (X 2024); Demagog, „Sztuczna inteligencja w&nbsp;Off Radio Kraków. Czego nauczył nas ten eksperyment?”</div>

<!--
- Kanał publicznego Radia Kraków; dziennikarzy zwolniono przed startem AI.
- Wygenerowany głos Szymborskiej komentował współczesne wydarzenia.
- Reakcje: petycja zwolnionego dziennikarza, pytania ministra cyfryzacji o zgodność z AI Act.
- Kwestie: zgoda spadkobierców, godność zmarłych, rola mediów publicznych.
-->

---

<!-- _class: p2 t-twor -->

<div class="center">
<div class="chips"><span class="chip"><img src="img/logos/fav_mercor_com.png">Mercor</span><span class="chip"><img src="img/logos/openai.png">OpenAI</span><span class="chip"><img src="img/logos/anthropic.svg">Anthropic</span></div>
<div class="big c">400&nbsp;$/h</div>
<div class="cap">tyle oferuje się prawnikom za uczenie AI…<br><span class="c">ich własnej pracy</span></div>
<div class="cap2">Sam Mercor płaci ok.&nbsp;30&nbsp;tys. ekspertom, średnio 110&nbsp;$/h (wg firmy).</div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_bloomberg_com.png">Bloomberg, „Doctors and Lawyers Are Joining AI’s $400-an-Hour Gig Economy” (X 2026), za: PYMNTS; Advisor Perspectives (3.02.2026)</div>

<!--
- Nowy zawód: „trener AI”. Eksperci (prawnicy, lekarze, finansiści) uczą modele swojej pracy.
- Programistom oferuje się do 120 $/h (Bloomberg, X 2026).
- Mercor to pośrednik dla laboratoriów AI.
-->

---

<!-- _class: q p2 t-twor -->

<div class="lab"><i class="sh ci"></i><i class="sh sq gd"></i><i class="sh tr w"></i></div>

# <em>400&nbsp;$/h</em> za nauczenie AI swojego zawodu. Bierzecie?

<div class="q2">Czy głos i&nbsp;styl twórcy to jego własność?</div>

<!--
- „I tak ktoś to zrobi” → dylemat więźnia całej profesji.
- Prawo autorskie chroni utwory, ale nie styl. Głos w Polsce może być dobrem osobistym, jak wizerunek.
-->

---

<!-- _class: p2 t-fiz ph -->

![bg left:40%](img/photos/amazon_robot.jpg)

<div class="kicker">Amazon · dokumenty wewnętrzne</div>

<div class="pull" style="font-size:110px">600&nbsp;tys.</div>
<div class="cap" style="margin-top:10px">pracowników Amazon może <b>nie zatrudnić</b><br>do 2033&nbsp;r. dzięki robotom</div>

<div class="card" style="margin-top:34px"><p style="font-size:27px"><b>Ale:</b> na sezon 2026 Amazon zatrudnia <b>ponad 300&nbsp;tys.</b> osób (+20% r/r).</p></div>

<div class="credit">Fot.: robot magazynowy Amazon · Geni, CC BY-SA 4.0, Wikimedia Commons</div>

<div class="src"><img class="sl" src="img/logos/fav_nytimes_com.png">The New York Times (21.10.2025), wewnętrzne dokumenty Amazon; Amazon, komunikat (20.10.2026) – zatrudnienie sezonowe</div>

<!--
- Dokumenty ujawnił NYT. Cel: 75% operacji zautomatyzowanych.
- „Nie zatrudnić” ≠ „zwolnić”: ten sam mechanizm co u juniorów.
- Dokumenty zalecały unikanie słów „automatyzacja” i „AI”. Amazon twierdzi, że nie odzwierciedlają strategii.
- Wzrost zatrudnienia sezonowego to pierwszy od 3 lat.
-->

---

<!-- _class: p2 t-fiz -->

<div class="center">
<div class="stats" style="gap:80px">
<div class="stat" style="max-width:480px"><div class="chips"><span class="chip"><img src="img/logos/fav_studentclearinghouse_org.png">National Student Clearinghouse</span></div><div class="n c">−8,1%</div><div class="l">studentów informatyki w&nbsp;USA:<br><b>największy spadek</b> wśród kierunków</div></div>
<div class="stat" style="max-width:480px"><div class="chips"><span class="chip"><img src="img/logos/fav_zety.png">Zety · ankieta</span></div><div class="n">53%</div><div class="l">pokolenia Z&nbsp;poważnie rozważa<br><b>pracę fizyczną</b></div></div>
</div>
<div class="cap2" style="margin-top:44px">Media mówią już o&nbsp;„toolbelt generation”.</div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_studentclearinghouse_org.png">National Student Clearinghouse Research Center (2025–2026); <img class="sl" src="img/logos/fav_cra_org.png">Computing Research Association (2026); Zety, ankieta pokolenia Z&nbsp;(2025), za: Scripps News</div>

<!--
- CRA: 62% ze 130 uczelni zgłasza spadek; rośnie inżynieria i kierunki medyczne.
- Zety to ankieta komercyjna, raczej sygnał nastrojów.
- Przyczynowość niepewna: dzisiejsi studenci wybierali kierunek kilka lat temu.
-->

---

<!-- _class: q p2 t-fiz -->

<div class="lab"><i class="sh ci"></i><i class="sh sq gd"></i><i class="sh tr w"></i></div>

# Elektryk czy programista? <em>Co doradzicie 15-latkowi?</em>

<div class="q2">Kto z&nbsp;Was wybrałby dziś inny kierunek?</div>

<!--
- Za elektrykiem: popyt, płace, budowa centrów danych.
- Przeciw: humanoidy, przejściowy boom, zdrowie.
- Nie musi być „albo–albo”: elektryk + AI, programista + wiedza z innej dziedziny.
-->

---

<!-- _class: p2 t-zysk -->

# Produktywność rośnie,<br><b>udział płac rekordowo niski</b>

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>1950 vs&nbsp;III kw. 2026</b></span><span><img src="img/icons/database-m.svg">sektor pozarolniczy, USA</span><span><img src="img/logos/bls.png">BLS</span><span><img src="img/icons/percent-m.svg">udział płac: % wartości produkcji wypłacany pracownikom</span></div>

<div class="grow">
<div class="share">
<div class="nm">początek lat 50.<small>szczyt udziału płac</small></div><div class="bar"><div class="w" style="width:65%">65% pracownicy</div><div class="k" style="width:35%">35% kapitał</div></div>
<div class="nm">III kw. 2026<small>najniżej od 1947 r.</small></div><div class="bar"><div class="w c" style="width:52.7%">52,7%</div><div class="k" style="width:47.3%">47,3% kapitał</div></div>
</div>
<div class="cap2" style="margin-top:38px;text-align:left; max-width:none">W&nbsp;tym samym kwartale produktywność (produkcja na godzinę pracy): <b>+4,9%</b> w&nbsp;skali roku, najwięcej od 2020&nbsp;r.</div>
</div>

<div class="src"><img class="sl" src="img/logos/bls.png">BLS, „Productivity and Costs, Third Quarter 2026, Revised” (8.12.2026) · <img class="sl" src="img/logos/indeed.svg">Indeed Hiring Lab, „Q1 2026 Productivity and Costs Release” (7.05.2026) – poziom z&nbsp;lat 50.</div>

<!--
- Udział płac: jaka część wytworzonej wartości trafia do pracowników, a jaka do kapitału.
- Paralela: „pauza Engelsa” (1790–1840), wzrost bez wzrostu płac.
- AI nie jest jedyną przyczyną: globalizacja, koncentracja rynku, słabsze związki.
-->

---

<!-- _class: p2 t-zysk -->

# Polacy używają AI.<br><b>Polskie firmy prawie wcale.</b>

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>2025</b></span><span><img src="img/icons/building-2-m.svg">% firm (10+ pracowników) używających co najmniej jednej technologii AI</span><span><img src="img/logos/fav_ec_europa.eu.png">Eurostat</span></div>

<div style="flex:1; display:grid; grid-template-columns: 1.5fr 1fr; gap:40px; align-items:center">
<div class="hbar noimg tight" style="grid-template-columns: 150px 1fr 76px; gap:14px 14px">
<span class="nm">Dania</span><div class="b"><i style="width:100%"></i></div><span class="v">42,0%</span>
<span class="nm">Finlandia</span><div class="b"><i style="width:90%"></i></div><span class="v">37,8%</span>
<span class="nm">Szwecja</span><div class="b"><i style="width:83%"></i></div><span class="v">35,0%</span>
<span class="nm">Średnia UE</span><div class="b"><i class="g" style="width:47.6%"></i></div><span class="v">20,0%</span>
<span class="nm">Bułgaria</span><div class="b"><i style="width:20.2%"></i></div><span class="v">8,5%</span>
<span class="nm" style="color:var(--c)">Polska</span><div class="b"><i class="c" style="width:20%"></i></div><span class="v c">8,4%</span>
<span class="nm">Rumunia</span><div class="b"><i style="width:12.4%"></i></div><span class="v">5,2%</span>
</div>
<div class="card top-c"><div class="hd"><img src="img/logos/fav_stat_gov.pl.png">GUS · osoby 16–74 lata</div><div class="n c">39,8%</div><p>Polaków używa AI.<br>Rok do roku: <b>+17,1&nbsp;pp</b></p></div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_ec_europa.eu.png">Eurostat, „Use of artificial intelligence in enterprises” (XII 2025, dane 2025) · <img class="sl" src="img/logos/fav_stat_gov.pl.png">GUS, „Społeczeństwo informacyjne w&nbsp;Polsce w&nbsp;2026 r.” (21.10.2026)</div>

<!--
- Eurostat liczy firmy z 10+ pracownikami.
- Ludzie używają AI na własną rękę, firmy tego nie organizują. Szansa (mniejszy szok) czy zagrożenie (spóźnimy się z produktywnością)?
-->

---

<!-- _class: q p2 t-zysk -->

<div class="lab"><i class="sh ci"></i><i class="sh sq gd"></i><i class="sh tr w"></i></div>

# Komu należy się <em>„dywidenda z&nbsp;AI”?</em>

<div class="vote">
<div><b>A</b>Akcjonariuszom: zaryzykowali kapitał</div>
<div><b>B</b>Pracownikom: krótszy tydzień, wyższe płace</div>
<div><b>C</b>Obywatelom: AI uczyło się na naszych danych</div>
</div>

<!--
- A: bez zysków nie ma inwestycji w AI.
- B: 15-godzinny tydzień Keynesa, eksperymenty z 4-dniowym tygodniem.
- C: fundusz Alaski wypłaca mieszkańcom dywidendę z ropy.
-->

---

<!-- _class: p2 t-co ph -->

![bg left:42%](img/photos/pope.jpg)

<div class="kicker">Watykan</div>

# Papież wybrał imię z&nbsp;powodu AI

<div class="tl" style="--n:2; margin-top:22px">
<div><div class="y">1891</div><div class="d"></div><div class="t">Leon XIII: encyklika o&nbsp;robotnikach</div></div>
<div><div class="y">25.05.2026</div><div class="d" style="background:var(--c)"></div><div class="t">Leon XIV: encyklika o&nbsp;AI</div></div>
</div>

<div class="quote" style="font-size:32px; margin-top:34px">…realna możliwość, że AI wyprze ludzką pracę na bardzo dużą skalę</div>

<div class="credit">Fot.: Leon XIV na loggii, 2025 · Edgar Beltrán / The Pillar, CC BY-SA 4.0, Wikimedia Commons</div>

<div class="src"><img class="sl" src="img/logos/fav_vatican_va.png">Leon XIV do kardynałów (10.05.2025); AP / PBS NewsHour (25.05.2026)</div>

<!--
- Leon XIII odpowiadał na rewolucję przemysłową („Rerum novarum”); Leon XIV wprost powiązał imię z AI.
- Encyklika „Magnifica humanitas”: prymat ludzkiej pracy, prawa pracowników, korzyści z AI nie tylko dla prywatnych rąk.
- Głos moralny z zasięgiem 1,4 mld wiernych.
-->

---

<!-- _class: p2 t-co -->

# Zakład o&nbsp;przyszłość:<br><b>termin mija w&nbsp;2030</b>

<div class="grow">

<div class="cards" style="--n:2; margin-top:24px">
<div class="card top-c"><div class="hd"><img src="img/logos/anthropic.svg">Dario Amodei, Anthropic · 2025</div><p style="font-size:30px; font-weight:600">AI zlikwiduje <b class="c">połowę</b> początkujących prac biurowych. Bezrobocie: <b class="c">10–20%</b> w&nbsp;1–5&nbsp;lat.</p></div>
<div class="card top-t"><div class="hd"><img src="img/logos/bls.png">Rzeczywistość, USA · 2026</div><div class="n" style="font-size:88px; margin-top:6px">4,2%</div><p>bezrobocie. Masowego wzrostu (jeszcze?) nie ma.</p></div>
</div>

<div style="margin-top:56px"><div style="position:relative; height:46px; margin:0 10px">
<div style="position:absolute; left:0; right:0; top:20px; height:6px; background:var(--line); border-radius:3px"></div>
<div style="position:absolute; left:0; width:21%; top:20px; height:6px; background:var(--t); border-radius:3px"></div>
<div style="position:absolute; left:50%; width:50%; top:14px; height:18px; background:repeating-linear-gradient(45deg, var(--c) 0 3px, var(--csoft) 3px 9px); border-radius:4px"></div>
<span style="position:absolute; left:0; top:-12px; font-size:22px; color:var(--mute)">0%</span>
<span style="position:absolute; left:50%; top:-14px; transform:translateX(-50%); font-family:'IBM Plex Mono', monospace; font-size:18px; color:var(--mute); text-transform:uppercase; letter-spacing:.03em">stopa bezrobocia w&nbsp;USA</span>
<span style="position:absolute; left:21%; top:36px; font-size:25px; font-weight:700; transform:translateX(-50%)">4,2% dziś</span>
<span style="position:absolute; left:75%; top:36px; font-size:25px; font-weight:700; color:var(--c); transform:translateX(-50%)">10–20% prognoza</span>
<span style="position:absolute; right:0; top:-12px; font-size:22px; color:var(--mute)">20%</span>
</div></div>

</div>

<div class="src"><img class="sl" src="img/logos/fav_axios_com.png">Axios, „Behind the Curtain: A&nbsp;white-collar bloodbath” (28.05.2025) · <img class="sl" src="img/logos/fav_fortune_com.png">Fortune (24.07.2026), stopa bezrobocia BLS za VI 2026</div>

<!--
- Dane o bezrobociu: VI 2026.
- Nawet sceptycy zgadzają się z Amodeiem, że juniorzy są najbardziej zagrożeni.
-->

---

<!-- _class: q p2 t-co -->

<div class="lab"><i class="sh ci"></i><i class="sh sq gd"></i><i class="sh tr w"></i></div>

# Rok 2030. <em>Kto miał rację?</em>

<div class="vote">
<div><b>A</b>Amodei: masowe bezrobocie w&nbsp;biurach</div>
<div><b>B</b>Jevons: tańsza praca to więcej pracy, jak u&nbsp;radiologów</div>
<div><b>C</b>Telefonistki: rynek się dostosuje, ale zapłacą juniorzy</div>
</div>

<div class="q2">Co z&nbsp;tego wynika dla Was, przyszłych informatyków?</div>

<!--
- A: dziś 4,2% bezrobocia w USA, prognoza Amodeiego to 10–20%.
- B: radiologów brakuje mimo AI; Slok przewiduje to samo dla prawników i księgowych.
- C: luka u 22–25-latków już rośnie (−15% → −19%), doświadczeni bez zmian.
- Pew: 71% Amerykanów spodziewa się mniej pracy.
-->

---

<!-- _class: p2 t-co -->

# Cztery rzeczy do zapamiętania

<div class="grow">

<div class="facts xl" style="gap:30px; margin-top:20px">
<div><img src="img/icons/history-t.svg"><span><b>Historia:</b> technologia zabiera stanowiska, nie pracę. Ale płacą za to konkretni ludzie.</span></div>
<div><img src="img/icons/door-closed-c.svg"><span><b>2026:</b> nie ma masowego bezrobocia. Są zamknięte drzwi dla juniorów.</span></div>
<div><img src="img/icons/megaphone-c.svg"><span><b>„Zwolnienia przez AI”:</b> część to realna zmiana, część to PR.</span></div>
<div><img src="img/icons/coins-t.svg"><span><b>Kluczowe pytanie:</b> kto dostanie owoce produktywności?</span></div>
</div>

</div>

---

<!-- _class: refs -->

# Źródła (1/2)

1. Challenger, Gray & Christmas, *Job Cut Announcement Report*, listopad 2026 (3.12.2026), challengergray.com
2. M. Massenkoff, P. McCrory, *Labor market impacts of AI: A&nbsp;new measure and early evidence*, Anthropic (5.03.2026)
3. Anthropic, *Anthropic Economic Index report: Cadences* (26.06.2026)
4. E. Brynjolfsson, B. Chandar, R. Chen, *Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of AI*, Stanford Digital Economy Lab (VIII 2025, rew. 12.08.2026)
5. Federal Reserve Bank of New York, *The Labor Market for Recent College Graduates* (III kw. 2026); Liberty Street Economics (V–VI 2026)
6. Yale Budget Lab, *Evaluating the Impact of AI on the Labor Market* + tracker (aktual. 1.12.2026)
7. P. Gmyrek i&nbsp;in., *Generative AI and Jobs: A&nbsp;Refined Global Index of Occupational Exposure*, ILO WP 140 (20.05.2025)
8. NASK, ILO, *Generatywna sztuczna inteligencja a&nbsp;polski rynek pracy* (VI 2025)
9. K. Tomlinson i&nbsp;in., *Working with AI: Measuring the Applicability of Generative AI to Occupations*, arXiv:2507.07935 (2025)
10. J. Feigenbaum, D. Gross, *Answering the Call of Automation*, QJE 139(3) (2024)
11. D. Autor, C. Chin, A. Salomons, B. Seegmiller, *New Frontiers: The Origins and Content of New Work, 1940–2018*, QJE 139(3) (2024)
12. J. Bessen, *Toil and Technology*, IMF Finance & Development (III 2015); D. Autor, *Why Are There Still So Many Jobs?*, JEP 29(3) (2015)
13. BLS, *Occupational Outlook Handbook: Tellers* (VIII 2026)
14. J.M. Keynes, *Economic Possibilities for our Grandchildren* (1930)
15. Ad Hoc Committee on the Triple Revolution (1964); National Commission on Technology, Automation, and Economic Progress (1966)
16. R. Allen, *Engels’ pause*, Explorations in Economic History 46(4) (2009); E. Hobsbawm, *The Machine Breakers* (1952)
17. Fortune: o G.&nbsp;Hintonie i&nbsp;radiologach (2025; 4.05.2026); o&nbsp;Block (27.02.2026); o&nbsp;McCrorym (24.07.2026); Radiology Business o&nbsp;wypowiedzi Hintona (2026)
18. The Register, *Block announces 40% layoffs* (27.02.2026); NBC News / Fortune o&nbsp;Salesforce (2.09.2025)
19. Resume.org, ankieta 1000 menedżerów rekrutacji (XII 2025, publ. 6.01.2026); Oxford Economics (I&nbsp;2026)
20. Bloomberg, wywiad z&nbsp;S. Siemiatkowskim (8.05.2025); Klarna, komunikat (27.02.2024)

<!--
- Część danych pochodzi od firm z interesem w temacie: Anthropic, OpenAI, PwC, serwisy z CV (Resume.org, Zety).
-->

---

<!-- _class: refs -->

# Źródła (2/2)

21. Writers Guild of America, *Summary of the 2023 WGA MBA*; SAG-AFTRA, *2023 TV/Theatrical Contracts*; oświadczenie ws. Tilly Norwood (IX 2025)
22. OKO.press, PAP, Demagog: Off Radio Kraków (X 2024)
23. Koalicja „Mój głos. Moja własność” (ZASP, ZZTD, ZZAP); Gazeta Prawna (2025); Rzeczpospolita, Lege Artis o&nbsp;wyroku SO w&nbsp;Warszawie ws. J.&nbsp;Łukomskiego (XI–XII 2026)
24. X. Hui, O. Reshef, L. Zhou, *The Short-Term Effects of Generative AI on Employment*, Organization Science (2024)
25. OpenAI, *AI’s effect on freelance work* (XI 2026)
26. Bloomberg, *Doctors and Lawyers Are Joining AI’s $400-an-Hour Gig Economy* (X 2026); Advisor Perspectives (3.02.2026)
27. TechCrunch o&nbsp;Waymo (2024–2026); Bloomberg (11.02.2026)
28. The New York Times, dokumenty Amazon o&nbsp;automatyzacji (21.10.2025); Amazon, zatrudnienie sezonowe (20.10.2026)
29. Interesting Engineering, *The Humanoid Robot Reality Check* (VII 2026); BMW Group; IDTechEx (2025)
30. Indeed Hiring Lab o&nbsp;elektrykach, za: Insurance Journal / Bloomberg (8.07.2026); Indeed Hiring Lab, *Hiring for the data center build-out* (14.07.2026); ABC (2026)
31. National Student Clearinghouse Research Center (2025–2026); Computing Research Association (2026); Zety (2025)
32. BLS, *Productivity and Costs, Q3 2026, Revised* (8.12.2026); Indeed Hiring Lab (7.05.2026)
33. PwC, *2026 Global AI Jobs Barometer*
34. E. Brynjolfsson, D. Li, L. Raymond, *Generative AI at Work*, QJE 140(2) (2025)
35. A. Humlum, E. Vestergaard, *Large Language Models, Small Labor Market Effects*, NBER WP 33777 (2025)
36. Eurostat, *Use of artificial intelligence in enterprises* (XII 2025); GUS, *Społeczeństwo informacyjne w&nbsp;Polsce w&nbsp;2026 r.* (21.10.2026)
37. Pew Research Center (18.08.2026; 16.09.2026; 9.12.2026)
38. AP / PBS NewsHour o&nbsp;encyklice *Magnifica humanitas* (25.05.2026)
39. E. Vivalt i&nbsp;in., *The Employment Effects of a&nbsp;Guaranteed Income*, NBER WP 32719 (2024); H.R. 10044 *AI Tax and Work Protection Act*, za: Fortune (1.09.2026); KJZZ (25.09.2026); AP o&nbsp;*American AI Sovereign Wealth Fund Act* (18.06.2026); Brookings (2026)
40. Axios, *Behind the Curtain: A&nbsp;white-collar bloodbath* (28.05.2025)
41. W.S. Jevons, *The Coal Question* (1865); Fortune, o&nbsp;S. Nadelli i&nbsp;paradoksie Jevonsa (27.01.2025); Fortune, T. Slok o&nbsp;„Jevons employment effect” (28.04.2026)

**Zdjęcia:** Wikimedia Commons (domena publiczna, CC BY, CC BY-SA, autorzy podani na slajdach). **Loga:** Simple Icons, favikony serwisów źródłowych. **Ikony:** Lucide.
