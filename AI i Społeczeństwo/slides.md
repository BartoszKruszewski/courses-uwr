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
  section.divider .bigsh.tr { width: 0; height: 0; border-left: 54px solid transparent; border-right: 54px solid transparent; border-bottom: 94px solid var(--cream); }
  :root { --t: #14203B; --c: #C4282F; --sand: #E09D3F; --line: #E2E0D9; --csoft: #E2E0D9; --tsoft: #E2E0D9; }
---

<!-- _class: title -->
<!-- _paginate: false -->

<div class="l"><div class="meta">AI i&nbsp;społeczeństwo · XII 2026</div><div>

# AI i&nbsp;rynek pracy

<p>Kto traci, kto zyskuje<br>i&nbsp;kto o&nbsp;tym decyduje?</p>

</div><div class="foot">Dane: stan na 13.12.2026</div></div><div class="r"><div style="background:var(--red)"><i class="bigsh ci"></i></div><div style="background:var(--gold)"><i class="bigsh sq"></i></div><div style="background:var(--cream)"><i class="bigsh tr"></i></div></div>

<!--
[PROWADZĄCY 1 · ok. 0:30]
- Powitanie, przedstawiamy się
- Temat: AI i rynek pracy, stan na grudzień 2026
- Forma: krótki problem → dane → pytanie do Was
- Dane: zawsze w stopce, źródła na końcu
-->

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
[PROWADZĄCY 1 · ok. 1:00]
- Haczyk na start: dwie liczby, które się „gryzą”
- Lewa: Challenger liczy ZAPOWIEDZI zwolnień, w których firma sama podała AI jako powód
  - to deklaracje firm, nie dowód przyczynowy
- Prawa: Anthropic porównał bezrobocie w zawodach z dużym „pokryciem” zadań przez AI vs zawody bez pokrycia (dane CPS, BLS)
  - różnica „mała i nieistotna statystycznie”
- Pytanie retoryczne: kto kłamie? Odpowiedź: nikt, ale mierzą co innego
-->

---

<!-- _class: divider -->

<div class="shapes"><i class="bigsh ci" style="background:var(--red)"></i><i class="bigsh sq" style="background:var(--gold)"></i><i class="bigsh tr"></i></div>

# Czy AI już zabiera pracę?

<p>200 lat historii i&nbsp;dane z&nbsp;tego roku</p>

<div class="agenda"><span><img src="img/icons/history-w.svg">Lekcje historii</span><span><img src="img/icons/chart-line-w.svg">Dane 2026</span><span><img src="img/icons/user-x-w.svg">Zwolnienia „przez AI”</span></div>

---

<!-- _class: t-hist ph -->

![bg left:40%](img/photos/luddite.jpg)

<div class="kicker">Anglia · 1811–1816</div>

# Luddyści rozbijają maszyny

<div class="facts">
<div><img src="img/icons/hammer-c.svg"><span>Niszczyli krosna, które odbierały im zarobek</span></div>
<div><img src="img/icons/gavel-c.svg"><span>1812: za niszczenie maszyn <b>kara śmierci</b></span></div>
<div><img src="img/icons/hourglass-c.svg"><span>Gospodarka rosła, a&nbsp;płace stały przez <b>ok.&nbsp;50 lat</b></span></div>
</div>

<div class="credit">„The Leader of the Luddites”, rycina z&nbsp;1812 r. · domena publiczna, Wikimedia Commons</div>

<div class="src">Frame Breaking Act 1812; E. Hobsbawm, „The Machine Breakers” (1952); R. Allen, „Engels’ pause”, <i>Explorations in Economic History</i> (2009)</div>

<!--
[PROWADZĄCY 1 · ok. 1:00]
- Luddyści to nie byli „głupi przeciwnicy postępu”
- Wykwalifikowani rzemieślnicy, którym maszyny obniżały płace
- Frame Breaking Act 1812: niszczenie maszyn = przestępstwo karane śmiercią
- Ok. 12 tys. żołnierzy (liczba z literatury historycznej, szacunek)
- „Pauza Engelsa” (Robert Allen, 2009):
  - ok. 1790–1840 produkt na pracownika rósł,
  - a płace realne prawie stały
  - zyski z technologii szły do właścicieli kapitału
- Zapamiętajcie to: wrócimy do tego w części II (udział płac w PKB)
-->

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
[PROWADZĄCY 1 · ok. 0:45]
- Keynes, 1930: termin „technological unemployment”
- Jego diagnoza: technologia oszczędza pracę szybciej, niż znajdujemy dla niej nowe zastosowania
- Ale był optymistą: problem „przejściowy”
- Prognoza: za ~100 lat dobrobyt 4–8× większy, tydzień pracy 15 h
- Dobrobyt: trafił. Czas pracy: zupełnie nie
- Puenta: ludzie wybrali więcej konsumpcji zamiast wolnego czasu
-->

---

<!-- _class: t-hist -->

# Panika z&nbsp;1964 i&nbsp;odpowiedź z&nbsp;1966

<div class="tl" style="--n:2; margin-top:46px">
<div><div class="y">1964</div><div class="d"></div><div class="t">„Triple Revolution”: list do prezydenta</div><div class="s">Naukowcy, m.in. noblista L.&nbsp;Pauling: automatyzacja wywoła <b>masowe bezrobocie</b></div></div>
<div><div class="y">1966</div><div class="d"></div><div class="t">Raport komisji prezydenckiej</div><div class="s">Wniosek cytowany do dziś:</div></div>
</div>

<div class="grow" style="align-items:center">
<div class="quote" style="font-size:54px">Technologia eliminuje miejsca pracy,<br>nie pracę.</div>
</div>

<div class="src">Ad Hoc Committee on the Triple Revolution, memorandum do L.B. Johnsona (22.03.1964); National Commission on Technology, Automation, and Economic Progress, „Technology and the American Economy” (1966)</div>

<!--
[PROWADZĄCY 1 · ok. 0:45]
- 1964: dokładnie ta sama panika co dziś, tylko słowo „cybernation” zamiast „AI”
- Sygnatariusze: m.in. Linus Pauling, Gunnar Myrdal
- Johnson powołał komisję, raport w 1966
- „Technology eliminates jobs, not work”
- Kolejne 60 lat: zatrudnienie w USA rosło
- Pytanie na później: czy to zdanie jest prawem natury, czy szczęściem?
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
[PROWADZĄCY 1 · ok. 1:15]
- Dlaczego najlepszy odpowiednik? Bo:
  - masowy zawód „wejściowy” dla młodych (ok. 4% młodych kobiet w latach 20.)
  - automatyzacja przyszła nagle, miasto po mieście (naturalny eksperyment)
- Metoda: porównanie miast przed i po „cutover”, dane ze spisów powszechnych
- Wynik w dwóch zdaniach:
  - RYNEK się dostosował (następne roczniki OK)
  - LUDZIE już zatrudnieni stracili (niższe płace, wypadanie z rynku)
- To jest wzór, który zobaczymy w danych z 2026: juniorzy vs ci, co już mają pracę
-->

---

<!-- _class: t-hist -->

# Bankomaty nie zabiły kasjerów.<br><b>Zrobiły to smartfony.</b>

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>1980–2035</b></span><span><img src="img/icons/users-m.svg">kasjerzy bankowi w&nbsp;USA (tellers)</span><span><img src="img/icons/database-m.svg">Bessen / Autor; BLS</span></div>

<div class="colchart" style="--n:4">
<div class="cc"><div class="area"><div class="bar g" style="height:83%"><div class="val">~500 tys.</div></div></div><div class="nm">1980</div><div class="dt">start bankomatów</div></div>
<div class="cc"><div class="area"><div class="bar" style="height:92%"><div class="val">~550 tys.</div></div></div><div class="nm">2010</div><div class="dt">400&nbsp;tys. bankomatów</div></div>
<div class="cc"><div class="area"><div class="bar c" style="height:56.5%"><div class="val">339 tys.</div></div></div><div class="nm">2025</div><div class="dt">bankowość mobilna</div></div>
<div class="cc"><div class="area"><div class="bar h" style="height:49%"><div class="val">295 tys.</div></div></div><div class="nm">2035</div><div class="dt">prognoza BLS</div></div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_imf_org.png">J. Bessen, „Toil and Technology”, IMF F&amp;D (III 2015); D. Autor, <i>J. of Economic Perspectives</i> (2015) · <img class="sl" src="img/logos/bls.png">BLS Occupational Outlook Handbook: Tellers (VIII 2026)</div>

<!--
[PROWADZĄCY 1 · ok. 1:15]
- Jak czytać: słupki = liczba kasjerów w USA; ostatni słupek kreskowany = prognoza
- Klasyczna „pocieszająca” historia (Bessen):
  - bankomat obniżył koszt oddziału (z 20 do 13 kasjerów na oddział, 1988–2004)
  - banki otworzyły o 43% więcej oddziałów w miastach → kasjerów nie ubyło
- Druga połowa historii, o której się nie mówi:
  - smartfon zabił wizyty w oddziale → 339 tys. w 2025 (BLS), dalszy spadek
- Uwaga metodyczna: 1980 i 2010 to zaokrąglone wartości z Autora (2015) za Bessenem, 2025 = baza projekcji BLS, różne serie
- Morał: ta sama technologia może najpierw tworzyć, potem niszczyć
-->

---

<!-- _class: t-hist -->

<div class="center">
<div class="chips"><span class="chip"><img src="img/logos/fav_mit_edu.png">MIT · D. Autor i&nbsp;in.</span></div>
<div class="big">60%</div>
<div class="cap">dzisiejszych miejsc pracy w&nbsp;USA to zawody,<br>których w&nbsp;1940&nbsp;r. <span class="c">nie było</span></div>
<div class="cap2">Nowe zawody powstają tam, gdzie technologia<br><b>wzmacnia</b> ludzi, a&nbsp;nie ich zastępuje.</div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_qje.png">D. Autor, C. Chin, A. Salomons, B. Seegmiller, „New Frontiers: The Origins and Content of New Work, 1940–2018”, <i>Quarterly Journal of Economics</i> 139(3), 2024</div>

<!--
[PROWADZĄCY 1 · ok. 0:45]
- Metoda: porównali nazwy zawodów w spisach powszechnych 1940–2018 z indeksami nowych zawodów
- ok. 60% zatrudnienia w 2018 = tytuły zawodów, których nie było w 1940
- Wniosek autorów: nowa praca powstaje głównie przez „augmentację” (AI/technologia jako narzędzie),
  a automatyzacja ją „zjada” → wynik netto zależy od tego, który efekt jest szybszy
- Kontrargument (do pytania): czy AI, które uczy się NOWYCH zadań szybciej niż my, też tak zadziała?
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
[PROWADZĄCY 1 · ok. 1:00]
- Hinton: noblista 2024, „ojciec chrzestny AI”
- 2016: „People should stop training radiologists now”
- Co się stało: AI (zatwierdzone przez FDA narzędzia) obniżyło koszt i czas badania
  → rośnie liczba badań → potrzeba więcej radiologów (paradoks Jevonsa)
- Radiolog to nie tylko „czytanie obrazów”: konsultacje, procedury, odpowiedzialność prawna
- Ale uczciwie: to że raz się nie sprawdziło, nie znaczy że nigdy się nie sprawdzi
-->

---

<!-- _class: q t-hist -->

<div class="lab"><i class="sh ci"></i><i class="sh sq gd"></i><i class="sh tr w"></i></div>

# Każda dotychczasowa panika była przesadzona. <em>Tym razem też?</em>

<div class="q2">Czy „rynek się dostosuje” pocieszyłoby telefonistkę z&nbsp;1925&nbsp;r.?</div>

<!--
[PROWADZĄCY 1 · ok. 2:30 dyskusji]
- Daj 10 sekund ciszy, nie odpowiadaj za salę
- Jeśli cisza: „Kto uważa, że tym razem jest inaczej? Ręka w górę”
- Argumenty, które mogą paść:
  - ZA „inaczej”: AI jest ogólna (nie jedna maszyna do jednego zadania), uczy się nowych zadań, tempo
  - PRZECIW: każda generacja tak myślała (1811, 1930, 1964, Hinton 2016)
- Dorzuć: telefonistki → rynek OK, ludzie nie; „w długim okresie wszyscy jesteśmy martwi” (Keynes)
-->

---

<!-- _class: t-dane -->

<div class="center">
<div class="chips"><span class="chip"><img src="img/logos/fav_ilo_org.png">Międzynarodowa Organizacja Pracy</span><span class="chip"><img src="img/logos/fav_nask_pl.png">NASK</span></div>
<div class="big" style="font-size:150px">1&nbsp;na&nbsp;4</div>
<div class="cap" style="font-size:36px">miejsc pracy na świecie jest narażone na generatywną AI</div>
<div class="stats3" style="margin-top:26px">
<div><div class="n">3,3%</div><div class="l">w&nbsp;najwyższej kategorii narażenia</div></div>
<div><div class="n c" style="font-size:54px">4,7% vs&nbsp;2,4%</div><div class="l">kobiety vs&nbsp;mężczyźni w&nbsp;najwyższej kategorii</div></div>
<div><div class="n t" style="font-size:54px">34% vs&nbsp;11%</div><div class="l">narażenie ogółem: kraje bogate vs&nbsp;biedne</div></div>
</div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_ilo_org.png">P. Gmyrek i&nbsp;in., „Generative AI and Jobs: A&nbsp;Refined Global Index of Occupational Exposure”, ILO Working Paper 140, 20.05.2025 (ILO + NASK)</div>

<!--
[PROWADZĄCY 1 · ok. 1:00]
- Indeks ILO: ok. 30 tys. zadań zawodowych, oceniono czy GenAI może je wykonać
- 4 „gradienty” narażenia; najwyższy = większość zadań wykonalna przez AI
- „Narażony” ≠ „zlikwidowany”: ILO mówi wprost, że większość zawodów się PRZEKSZTAŁCI
- Najbardziej narażone: prace biurowe (clerical)
- Kobiety: częściej w pracy biurowej/administracyjnej → większe narażenie
- Bogate kraje: więcej pracy umysłowej → większe narażenie (odwrotnie niż przy robotach!)
-->

---

<!-- _class: t-dane -->

# Polska: <b>5,1 mln</b> miejsc pracy narażonych na GenAI

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>VI 2025</b></span><span><img src="img/icons/globe-m.svg">Polska, 427 zawodów (ISCO-08)</span><span><img src="img/icons/database-m.svg">NASK + ILO</span></div>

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
[PROWADZĄCY 1 · ok. 1:00]
- Jak czytać: % pracujących w zawodach z jakimkolwiek narażeniem na GenAI
- 30% = ok. 5,1 mln stanowisk
- Różnica płci jest w KAŻDEJ grupie wieku: kobiety 39%, mężczyźni 23%
- Powód: struktura zawodów (administracja, biuro, finanse)
- Ciekawostka z tego samego badania: 25% kobiet i 22% mężczyzn boi się utraty pracy
- Najwyższy gradient (największe ryzyko): ok. 4,9% pracujących
-->

---

<!-- _class: t-dane -->

# Zawody najbliższe AI: <b>tłumacze na czele</b>

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>I–IX 2024</b></span><span><img src="img/icons/database-m.svg">200 tys. rozmów z&nbsp;Bing Copilot</span><span><img src="img/icons/percent-m.svg">wskaźnik „AI applicability” (0–1)</span></div>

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
[PROWADZĄCY 1 · ok. 1:00]
- Metoda: co ludzie realnie robią z Copilotem → mapowanie na zadania zawodów (O*NET)
- Wskaźnik łączy: jak często zadanie pojawia się w rozmowach, jak skutecznie AI je wykonuje, jaki zakres zawodu obejmuje
- Skala 0–1, oś od 0 do 0,5 (więc słupki są „długie”, ale max to 0,49)
- Najmniej narażeni (dół listy): pomocnicy pielęgniarscy, operatorzy pogłębiarek, masażyści → praca fizyczna z ludźmi
- Autorzy: to NIE jest lista zawodów do likwidacji, tylko miara nakładania się
- Ciekawostka: „Spikerzy radiowi” → za chwilę Off Radio Kraków
-->

---

<!-- _class: t-dane -->

# Co AI <em>faktycznie</em> robi w&nbsp;pracy?

<div class="grow">

<div class="cards" style="--n:3; margin-top:22px">
<div class="card top-c"><div class="hd"><img src="img/icons/cpu-c.svg">Programiści komputerowi</div><div class="n c">75%</div><p>zadań zawodu realnie wykonywanych z&nbsp;Claude</p></div>
<div class="card top-c"><div class="hd"><img src="img/icons/file-text-c.svg">Wprowadzanie danych</div><div class="n c">67%</div><p>zadań pokrytych; w&nbsp;czołówce też obsługa klienta</p></div>
<div class="card top-t"><div class="hd"><img src="img/icons/hand-t.svg">Kucharze, barmani, ratownicy</div><div class="n">0%</div><p>pokrycia ma ok. <b>30% pracowników</b> w&nbsp;USA</p></div>
</div>

<div style="margin-top:24px">
<div class="card dk" style="font-size:29px; text-align:center; display:block">Wynik: <b class="gd">brak wzrostu bezrobocia</b> w&nbsp;najbardziej narażonych zawodach</div>
</div>

</div>

<div class="src"><img class="sl" src="img/logos/anthropic.svg">M. Massenkoff, P. McCrory, „Labor market impacts of AI: A&nbsp;new measure and early evidence”, Anthropic, 5.03.2026 (dane: Anthropic Economic Index, O*NET, CPS)</div>

<!--
[PROWADZĄCY 1 · ok. 1:00]
- „Observed exposure”: zadanie się liczy, jeśli (1) teoretycznie LLM może je przyspieszyć i (2) ludzie NAPRAWDĘ używają do tego Claude w pracy
- Pełna automatyzacja = waga 1, wspomaganie = waga 0,5
- Narażeni pracownicy: częściej kobiety (+16 pp), zarabiają o 47% więcej, 4× częściej mają doktorat/magisterkę
  → to pierwsza fala automatyzacji, która uderza w lepiej wykształconych
- Metoda dla bezrobocia: difference-in-differences, górny kwartyl vs zero narażenia
- Wykryliby wzrost o ~1 pp; nie widać go
- Uwaga: to dane z firmy, która sprzedaje AI (ale wynik jest dla niej „niewygodny” w obie strony)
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
<div class="cap2" style="margin-top:34px;text-align:left; max-width:none">Zatrudnienie względem rówieśników w&nbsp;zawodach mało narażonych.<br>Spadki tam, gdzie AI <b>zastępuje</b>, a&nbsp;nie wspomaga.</div>
</div>

<div class="src"><img class="sl" src="img/logos/stanford.png">E. Brynjolfsson, B. Chandar, R. Chen, „Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of AI”, Stanford Digital Economy Lab (VIII 2025, rew. 12.08.2026)</div>

<!--
[PROWADZĄCY 1 · ok. 1:30] — kluczowy slajd części I
- „Kanarki w kopalni”: młodzi = pierwszy sygnał
- Jak czytać: o ile % zatrudnienie młodych w zawodach narażonych jest NIŻSZE, niż gdyby rosło jak u rówieśników z zawodów mało narażonych
- Wg tej samej (rewidowanej) metodologii: dane do VII 2025 −15%, do VI 2026 −19% → luka się poszerza
- Mechanizm wg autorów: głównie mniej przyjęć młodych, nie więcej zwolnień
- Doświadczeni w tych samych zawodach: brak luki, czasem wzrost
- Przykłady: młodzi programiści i konsultanci obsługi klienta → duże spadki
- Autorzy sprawdzili: stopy procentowe, praca zdalna, boom/krach w tech NIE tłumaczą tego wzoru
- Ale: to dane opisowe, nie dowód przyczynowy (autorzy sami to podkreślają)
- Dashboard aktualizowany co miesiąc (Stanford DEL, „Canaries Dashboard”)
- Uwaga: pierwsza wersja (VIII 2025) podawała 13%, ale liczoną inaczej; luki w danych ADP są większe niż w badaniach ankietowych
-->

---

<!-- _class: t-dane -->

<div class="center">
<div class="quote" style="font-size:70px; font-weight:700; letter-spacing:-0.04em">AI nie zwalnia.<br><span class="c">AI nie zatrudnia.</span></div>
<div class="stats" style="margin-top:46px; gap:70px">
<div class="stat" style="max-width:440px"><div class="chips"><span class="chip"><img src="img/logos/stanford.png">Stanford</span></div><div class="l">Luka to <b>mniej przyjęć</b>,<br>a&nbsp;nie więcej zwolnień</div></div>
<div class="stat" style="max-width:440px"><div class="chips"><span class="chip"><img src="img/logos/anthropic.svg">Anthropic</span></div><div class="l">Szansa młodych na pracę w&nbsp;narażonym zawodzie: <b>ok.&nbsp;−14%</b></div></div>
</div>
</div>

<div class="src"><img class="sl" src="img/logos/stanford.png">Brynjolfsson, Chandar, Chen (rew. 12.08.2026) · <img class="sl" src="img/logos/anthropic.svg">Massenkoff, McCrory, Anthropic (III 2026), dane CPS; wynik „ledwo istotny statystycznie”</div>

<!--
[PROWADZĄCY 1 · ok. 0:45]
- Najważniejszy mechanizm 2026 roku: drzwi się nie otwierają, a nie: ktoś jest wyrzucany
- Dlatego bezrobocie ogółem stoi w miejscu, a młodzi to czują
- Anthropic: job-finding rate do zawodów narażonych spadł ok. 14% vs 2022; w zawodach mało narażonych stabilnie ~2% miesięcznie
- Uczciwie: u Anthropic to „sugestywne”, na granicy istotności
-->

---

<!-- _class: t-dane -->

# Dyplom chroni <b>słabiej niż kiedyś</b>

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>III kw. 2026</b></span><span><img src="img/icons/graduation-cap-m.svg">absolwenci 22–27 lat, USA</span><span><img src="img/icons/database-m.svg">NY Fed (dane CPS)</span></div>

<div class="center">
<div class="stats" style="gap:80px">
<div class="stat"><div class="n c">5,2%</div><div class="l">bezrobocie świeżych absolwentów</div></div>
<div class="stat"><div class="n g">ok.&nbsp;4%</div><div class="l">bezrobocie ogółem</div></div>
<div class="stat"><div class="n c">42,5%</div><div class="l">pracuje poniżej kwalifikacji</div></div>
</div>
<div class="cap2" style="margin-top:44px">Kiedyś absolwent miał <b>niższe</b> bezrobocie niż ogół.<br>Dziś jest odwrotnie.</div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_newyorkfed_org.png">Federal Reserve Bank of New York, „The Labor Market for Recent College Graduates”, aktualizacja za III kw. 2026 (XI 2026)</div>

<!--
[PROWADZĄCY 1 · ok. 1:00]
- NY Fed: kwartalny monitoring absolwentów (22–27 lat, licencjat+)
- III kw. 2026: 5,2% (najniżej od ponad roku, ale wciąż powyżej średniej)
- Niedopasowanie (underemployment): 42,5%, rośnie
- Kluczowe: odwrócenie relacji „absolwent vs ogół” – wcześniej dyplom = niższe bezrobocie
- Czy to AI? → następny slajd: sceptycy
-->

---

<!-- _class: t-dane -->

# Sceptycy: <em>„to nie AI, to…”</em>

<div class="grow">

<div class="cards" style="--n:3; margin-top:26px">
<div class="card"><div class="hd"><img src="img/logos/fav_budgetlab_yale.edu.png">Yale Budget Lab</div><p class="ttl" style="font-size:32px">…na razie nic niezwykłego</p><p class="muted">Struktura zawodów nie zmienia się w&nbsp;rytm wdrażania AI</p></div>
<div class="card"><div class="hd"><img src="img/logos/fav_newyorkfed_org.png">NY Fed</div><p class="ttl" style="font-size:32px">…praca zdalna</p><p class="muted">Tłumaczy ok.&nbsp;<b>64%</b> wzrostu bezrobocia absolwentów</p></div>
<div class="card"><div class="hd"><img src="img/logos/anthropic.svg">Anthropic, P. McCrory</div><p class="ttl" style="font-size:32px">…jeszcze za wcześnie</p><p class="muted">Ekonomista Anthropic: brak istotnego wzrostu bezrobocia</p></div>
</div>

</div>

<div class="src"><img class="sl" src="img/logos/fav_budgetlab_yale.edu.png">Yale Budget Lab, „Evaluating the Impact of AI on the Labor Market” (2025–2026) · <img class="sl" src="img/logos/fav_newyorkfed_org.png">Liberty Street Economics (V–VI 2026) · <img class="sl" src="img/logos/fav_fortune_com.png">Fortune (24.07.2026)</div>

<!--
[PROWADZĄCY 1 · ok. 1:00]
- Uczciwość: większość „poważnych” instytucji NIE widzi jeszcze efektu AI w danych makro
- Yale: porównują tempo zmian struktury zawodów z poprzednimi rewolucjami (komputery, internet) → nic nadzwyczajnego
- Yale (tracker, IV 2026): struktura zawodów zmienia się nieco szybciej niż dawniej, ale nie w sposób zgodny z wdrażaniem AI
- NY Fed (VI 2026): praca zdalna utrudnia start młodym (mniej mentoringu, rekrutacji juniorów) → 64% wzrostu
- Anthropic McCrory: stopa bezrobocia 4,2% (VI 2026)
- Teza do dyskusji: „brak dowodu” to nie „dowód braku”, a juniorzy to wczesny sygnał
-->

---

<!-- _class: q t-dane -->

<div class="lab"><i class="sh ci"></i><i class="sh sq gd"></i><i class="sh tr w"></i></div>

# Dziś bez juniorów. <em>Skąd za 10 lat seniorzy?</em>

<div class="q2">Czy państwo powinno dopłacać do zatrudniania absolwentów?</div>

<!--
[PROWADZĄCY 1 · ok. 2:30 dyskusji]
- Dobre pytanie pomocnicze: „Kto z Was szukał stażu w tym roku? Jak było?”
- Argument: junior = inwestycja w przyszłego seniora; jeśli wszyscy firmy oszczędzają → „tragedia wspólnego pastwiska”
- Kontra: może seniorem zostanie się inaczej (AI jako mentor, krótsza ścieżka)
- Kontra 2: dopłaty = sztuczne utrzymywanie zbędnych etatów?
-->

---

<!-- _class: t-zw -->

# „Zwolnienia przez AI”: <b>+160%</b> w&nbsp;rok

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>I–XI 2025 vs&nbsp;I–XI 2026</b></span><span><img src="img/icons/database-m.svg">zwolnienia, które firma uzasadniła AI</span></div>

<div style="flex:1; display:grid; grid-template-columns: 1.15fr 1fr; gap:40px">
<div class="colchart" style="--n:2; padding:0 20px; margin-bottom:34px">
<div class="cc"><div class="area"><div class="bar g" style="height:38%"><div class="val">54,7 tys.</div></div></div><div class="nm">I–XI 2025</div></div>
<div class="cc"><div class="area"><div class="bar c" style="height:98%"><div class="val">142,4 tys.</div></div></div><div class="nm">I–XI 2026</div></div>
</div>
<div class="grow" style="gap:22px">
<div class="pull">21%<small>wszystkich zwolnień w&nbsp;2026 r.</small></div>
<div class="pull">28%<small>w&nbsp;listopadzie, nie tylko w&nbsp;tech</small></div>
<div class="pull t">214 tys.<small>łącznie od 2023 r.</small></div>
</div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_challengergray_com.png">Challenger, Gray &amp; Christmas, „Job Cut Announcement Report”, listopad 2026 (3.12.2026). Liczone są deklaracje firm, a&nbsp;nie zweryfikowane przyczyny.</div>

<!--
[PROWADZĄCY 1 · ok. 1:15]
- Challenger: firma outplacementowa, od lat 90. liczy ZAPOWIEDZI zwolnień w USA
- Kategoria „Artificial Intelligence” = firma sama publicznie wskazała AI
- I–XI 2026: 142 393 (21% wszystkich), +160% vs 54 694 rok wcześniej
- Miesiące bardzo zmienne: maj 38,6 tys., październik tylko 1,3 tys., listopad 21 tys.
- Listopad: dobra konsumpcyjne (16,8 tys. cięć ogółem) i ubezpieczenia (5,7 tys., rekord), m.in. Allstate
- Kontekst: wszystkie zwolnienia I–XI 2026 = 692 tys., to MNIEJ niż w 2025 (−41%)
  → udział AI rośnie, ale ogólna fala zwolnień maleje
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
[PROWADZĄCY 1 · ok. 1:00]
- Block = Square + Cash App
- Uzasadnienie Dorseya: „narzędzia inteligencji” zmieniły, co znaczy budować i prowadzić firmę
- Odprawy: 20 tygodni pensji + tydzień za rok stażu; koszt 450–500 mln $
- Akcje: ponad +20% po sesji
- Dorsey: „w ciągu roku większość firm dojdzie do tego samego wniosku”
- Analitycy: brak szczegółów, JAK dokładnie AI zastąpiło te role
- Klucz emocjonalny: rynek NAGRODZIŁ zwolnienie 40% ludzi w zdrowej firmie
-->

---

<!-- _class: t-zw ph -->

![bg left:34%](img/photos/benioff.jpg)

<div class="kicker">Salesforce · wrzesień 2025</div>

<div class="quote" style="font-size:46px">Zmniejszyłem to z&nbsp;9&nbsp;000 do ok.&nbsp;5&nbsp;000 głów, bo potrzebuję <span class="c">mniej głów</span>.</div>
<div class="who" style="font-size:27px"><b>Marc Benioff</b>, CEO Salesforce, o&nbsp;dziale wsparcia.<br>Połowę rozmów prowadzą agenci AI.</div>

<div class="credit">Fot.: M. Benioff, 2024 · DHS, domena publiczna, Wikimedia Commons</div>

<div class="src"><img class="sl" src="img/logos/salesforce.svg">M. Benioff, podcast „The Logan Bartlett Show” (IX 2025), za: NBC News, Fortune (2.09.2025), tłum. własne</div>

<!--
[PROWADZĄCY 1 · ok. 0:45]
- 4 000 etatów w supporcie, bez zwalniania „na raz”: nie obsadzano wakatów + przesunięcia do sprzedaży
- Język „heads” → emocje
- Kontra (The Register): własne benchmarki Salesforce pokazywały, że agenci LLM słabo radzą sobie z zadaniami CRM
- Wcześniej Benioff mówił, że AI „wspomaga, nie wiem czy zastępuje”
-->

---

<!-- _class: t-zw -->

# Wielcy, którzy powiedzieli „AI”

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>2025–2026</b></span><span><img src="img/icons/user-x-m.svg">zwolnienia łączone z&nbsp;AI</span></div>

<div class="grow">
<div class="hbar" style="grid-template-columns: 30px 300px 1fr 110px; gap:20px 16px">
<img src="img/logos/amazon.png"><span class="nm">Amazon<small>X 2025 + I&nbsp;2026</small></span><div class="b"><i class="c" style="width:100%"></i></div><span class="v">~30 tys.</span>
<img src="img/logos/oracle.svg"><span class="nm">Oracle<small>spadek zatrudnienia, rok fin. 2026</small></span><div class="b"><i class="c" style="width:70%"></i></div><span class="v">~21 tys.</span>
<img src="img/logos/fav_block_xyz.png"><span class="nm">Block<small>II 2026 · 40% firmy</small></span><div class="b"><i class="c" style="width:13.3%"></i></div><span class="v">~4 tys.</span>
<img src="img/logos/salesforce.svg"><span class="nm">Salesforce<small>2025 · wsparcie</small></span><div class="b"><i class="c" style="width:13.3%"></i></div><span class="v">~4 tys.</span>
</div>
<div class="cap2" style="margin-top:34px;text-align:left; max-width:none">Amazon oficjalnie: „mniej warstw zarządzania”.<br>Oracle: cięcia, by sfinansować centra danych.</div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_reuters_com.png">Al Jazeera / Reuters (28.01.2026) – Amazon; Tom’s Hardware, TechRepublic – Oracle, raport 10-K (2026); Fortune (27.02.2026) – Block; NBC News (IX 2025) – Salesforce</div>

<!--
[PROWADZĄCY 1 · ok. 1:00]
- Amazon: ok. 14 tys. (X 2025) + ok. 16 tys. (I 2026) stanowisk korporacyjnych
  - Jassy (VI 2025): AI „zmniejszy naszą korporacyjną siłę roboczą w najbliższych latach”
  - oficjalnie przy cięciach: biurokracja, warstwy menedżerskie
- Oracle: raport roczny FY2026: zatrudnienie spadło ze 162 do 141 tys. (−21 tys., ~13%); to spadek netto, nie liczba zwolnień; ok. 1,8 mld $ kosztów restrukturyzacji; firma pisze, że wdrożenia AI „doprowadziły do redukcji”
  - jednocześnie gigantyczne wydatki na centra danych (umowy z OpenAI, Meta)
  - ludzie płacą za GPU
- Różne trackery podają różne liczby — tu wartości przybliżone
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
[PROWADZĄCY 1 · ok. 0:45]
- Uwaga na jakość: to ankieta serwisu z CV (self-report), nie badanie naukowe — ale dobrze pokazuje motywację
- 17% przyznaje wprost: „obwiniam AI, choć chodzi o budżet”; 42%: „w pewnym stopniu”
- Oxford Economics (I 2026): firmy nie zastępują pracowników AI na znaczącą skalę
- Altman: część firm robi „AI washing” zwolnień, które i tak by przeprowadziły
- Dlaczego warto? Inwestorzy: AI = efektywność = wyższa wycena (Block +20%)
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
[PROWADZĄCY 1 · ok. 0:45]
- Klarna była „plakatem” zastępowania ludzi przez AI (współpraca z OpenAI)
- 2025: Siemiatkowski w Bloombergu: poszliśmy za daleko, jakość spadła
- Nowy model: zdalni konsultanci (studenci, mieszkańcy wsi, fani marki), „model Ubera”
- Klarna zaprzecza, że to odwrót od AI: ludzie do trudniejszych spraw
- Morał: automatyzacja ≠ zawsze opłacalna, klienci też mają zdanie
-->

---

<!-- _class: q t-zw -->

<div class="lab"><i class="sh ci"></i><i class="sh sq gd"></i><i class="sh tr w"></i></div>

# Rekordowe zyski i&nbsp;−40% ludzi „bo&nbsp;AI”. <em>Rozsądek czy zdrada?</em>

<div class="q2">Czy opodatkować zwolnienia uzasadniane AI?</div>

<!--
[PROWADZĄCY 1 · ok. 2:30 dyskusji]
- Jeśli sala milczy: „Kto z Was, będąc akcjonariuszem Block, głosowałby przeciw?”
- ZA: firma ma obowiązek wobec właścicieli, lepiej zwolnić teraz niż upaść później (Kodak)
- PRZECIW: AI-washing, ludzie jako koszt, umowa społeczna
- Podatek: kto zdefiniuje „zwolnienie przez AI”? Firmy po prostu przestaną mówić „AI” → AI-washing w drugą stronę
- PRZEKAZANIE GŁOSU: „To był świat biur i korporacji. [Prowadzący 2] pokaże, co dzieje się z artystami, kierowcami i… elektrykami.”
-->

---

<!-- _class: divider p2 -->

<div class="shapes"><i class="bigsh ci" style="background:var(--red)"></i><i class="bigsh sq" style="background:var(--gold)"></i><i class="bigsh tr"></i></div>

# Kto wygrywa, kto przegrywa i&nbsp;co dalej?

<p>Od aktorów, przez robotaksówki, po pieniądze i&nbsp;politykę</p>

<div class="agenda"><span><img src="img/icons/mic-vocal-w.svg">Twarz i&nbsp;głos</span><span><img src="img/icons/hard-hat-w.svg">Praca fizyczna</span><span><img src="img/icons/coins-w.svg">Kto zgarnia zyski</span><span><img src="img/icons/landmark-w.svg">Co z&nbsp;tym zrobić</span></div>

---

<!-- _class: p2 t-twor ph -->

![bg left:46%](img/photos/wga.jpg)

<div class="kicker">Hollywood · 2023</div>

# Pierwszy wielki strajk przeciw AI

<div class="facts">
<div><img src="img/icons/clapperboard-c.svg"><span><b>148 dni</b> strajku scenarzystów, <b>118 dni</b> aktorów</span></div>
<div><img src="img/icons/file-text-c.svg"><span>AI nie może pisać ani poprawiać scenariuszy</span></div>
<div><img src="img/icons/eye-off-c.svg"><span>Zgoda i&nbsp;zapłata za każdą cyfrową replikę aktora</span></div>
</div>

<div class="credit">Fot.: pikieta WGA, Nowy Jork, 2023 · Fabebk, CC BY-SA 4.0, Wikimedia Commons</div>

<div class="src">Writers Guild of America, „Summary of the 2023 WGA MBA” (IX 2023); SAG-AFTRA, „TV/Theatrical Contracts 2023: Summary” (XI 2023)</div>

<!--
[PROWADZĄCY 2 · ok. 1:00]
- WGA: 2.05–27.09.2023 (148 dni); SAG-AFTRA: 14.07–9.11.2023 (118 dni)
- Pierwszy raz AI była jednym z GŁÓWNYCH postulatów masowego strajku
- Dziś to wzór dla innych branż: związki zawodowe negocjują zasady użycia AI
- Potem: strajk aktorów gier wideo (SAG-AFTRA, 2024–2025) o głos i ruch
-->

---

<!-- _class: p2 t-twor ph -->

![bg left:40%](img/photos/sag.jpg)

<div class="kicker">IX 2025 · „aktorka” AI</div>

<div class="quote" style="font-size:40px">Tilly Norwood nie jest aktorką. To postać z&nbsp;programu wytrenowanego na pracy aktorów, <span class="c">bez zgody i&nbsp;zapłaty</span>.</div>
<div class="who" style="font-size:27px"><b>SAG-AFTRA</b>, gdy agencje chciały podpisać<br>kontrakt z&nbsp;postacią AI</div>

<div class="credit">Fot.: pikieta SAG-AFTRA, 2023 · Phil Roeder, CC BY 2.0, Wikimedia Commons</div>

<div class="src">SAG-AFTRA, oświadczenie (30.09.2025), za: NBC News, CBS News, NPR (IX–X 2025), tłum. własne</div>

<!--
[PROWADZĄCY 2 · ok. 0:45]
- Tilly Norwood: postać stworzona przez studio Particle6 / Xicoia (Eline Van der Velden)
- Zurich Summit (27.09.2025): „rozmawiamy z agencjami”
- Reakcje: Emily Blunt „przerażające”, Natasha Lyonne: bojkot agencji
- Twórczyni: „to dzieło sztuki, nie zastępstwo aktorów”
- Pytanie w tle: czy „aktor” musi być człowiekiem?
-->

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
[PROWADZĄCY 2 · ok. 1:15]
- Off Radio Kraków: kanał Radia Kraków (media publiczne)
- Zwolniony m.in. dziennikarz Mateusz Demski, napisał list otwarty i petycję
- Rozgłośnia: „eksperyment badawczo-medialny” o wpływie AI na media
- „Wywiad” z Szymborską: wygenerowany głos poetki komentował współczesne wydarzenia
- Minister Gawkowski: pytania o zgodność z AI Act (wiarygodność, oznaczanie treści)
- Po ok. tygodniu: koniec „eksperymentu”, likwidator przyznał, że formuła się nie sprawdziła
- Emocje: zgoda rodziny/fundacji? Godność zmarłych? Rola mediów publicznych?
-->

---

<!-- _class: p2 t-twor -->

<div class="center">
<div class="chips"><span class="chip"><img src="img/logos/fav_zasp_pl.png">ZASP</span><span class="chip"><img src="img/icons/mic-vocal-k.svg">Twórcy dubbingu</span><span class="chip"><img src="img/icons/users-k.svg">Aktorzy polscy</span></div>
<div class="quote" style="font-size:80px">Mój głos.<br>Moja własność.</div>
<div class="cap2" style="margin-top:32px; max-width:1000px">Lektor <b>Jarosław Łukomski</b> usłyszał „swój” głos<br>w&nbsp;reklamie, której nie nagrał. XI&nbsp;2026: <b>wygrał w&nbsp;sądzie</b>.</div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_zasp_pl.png">Koalicja „Mój głos. Moja własność” (ZASP, ZZTD, ZZAP); Gazeta Prawna, „Aktorzy kontra sztuczna inteligencja. »Kradzież głosu« trafia do sądu”; Super Biznes</div>

<!--
[PROWADZĄCY 2 · ok. 1:00]
- Postulaty: zgoda na użycie głosu przez AI, jawność danych treningowych, oznaczanie treści AI, prawo do usunięcia, realne kary
- Głos jako dobro osobiste (jak wizerunek)
- Łukomski: syntetyczny model jego barwy w reklamie przydomowych oczyszczalni (JFC Polska) → pozew w SO w Warszawie; 13.11.2026 pierwszy taki wyrok w Polsce: zadośćuczynienie i przeprosiny (kwoty niższe niż żądane)
- Problem: wcześniej podpisywane kontrakty dają producentom szerokie prawa
- Dubbing: jedna z pierwszych branż, którą AI realnie wypiera (też Niemcy, Francja: „Touche pas à ma VF”)
-->

---

<!-- _class: p2 t-twor -->

# Pierwsi w&nbsp;kolejce: <b>freelancerzy od słów</b>

<div class="grow">

<div class="cards" style="--n:3; margin-top:26px">
<div class="card top-c"><div class="hd"><img src="img/logos/upwork.svg">Upwork, 2023</div><div class="n c">−5,2%</div><p>zarobki freelancerów-pisarzy po premierze ChatGPT</p></div>
<div class="card top-c"><div class="hd"><img src="img/icons/languages-c.svg">Tłumacze</div><div class="n c">exit</div><p>Rynek częściej opuszczają <b>doświadczeni</b> tłumacze</p></div>
<div class="card top-t"><div class="hd"><img src="img/logos/openai.png">OpenAI + Upwork, XI 2026</div><div class="n">43/63</div><p>kategorii zleceń: popyt się <b>przesuwa</b>, a&nbsp;nie znika</p></div>
</div>

<div class="cap2" style="text-align:left; margin-top:36px">Duolingo, IV&nbsp;2025: „AI-first”, czyli mniej kontraktorów.</div>

</div>

<div class="src">X. Hui, O. Reshef, L. Zhou, „The Short-Term Effects of Generative AI on Employment”, <i>Organization Science</i> (2024); badania U. Kopenhaskiego i&nbsp;arXiv (2024–2025) · <img class="sl" src="img/logos/openai.png">OpenAI, „AI’s effect on freelance work” (XI 2026)</div>

<!--
[PROWADZĄCY 2 · ok. 1:00]
- Hui, Reshef, Zhou: porównanie freelancerów w pisaniu vs zawodach mniej narażonych, przed/po ChatGPT
  - spadek liczby zleceń o 2% i zarobków o 5,2% miesięcznie; najlepsi też tracili
- U. Kopenhaski: >3 mln ogłoszeń, popyt na tłumaczenia i copywriting wyraźnie spadł
- Tłumacze: paradoks — odchodzą ci z doświadczeniem (mają lepsze alternatywy)
- OpenAI + Upwork (XI 2026): 43 z 63 kategorii → popyt przesuwa się od zadań typowych dla ChatGPT do mniej typowych
  - uwaga: badanie współautorstwa firmy AI
- Duolingo: memo Luisa von Ahna (IV 2025) „AI-first” → bojkot użytkowników → sprostowanie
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
[PROWADZĄCY 2 · ok. 1:00]
- Nowy zawód: „AI trainer / expert model trainer”
- Stawki: prawnicy (prawa obywatelskie) do 400 $/h, programiści do 120 $/h; średnio wg Mercora 110 $/h
- Klienci Mercora: laboratoria AI (OpenAI, Anthropic i in.)
- Ironia: najlepiej opłacana praca 2026 = kodyfikacja własnej wiedzy, żeby AI mogło ją zastąpić
- Pozwy: zarzuty monitorowania komputerów i użycia nagranych rozmów kwalifikacyjnych do trenowania AI (Mercor zaprzecza)
-->

---

<!-- _class: q p2 t-twor -->

<div class="lab"><i class="sh ci"></i><i class="sh sq gd"></i><i class="sh tr w"></i></div>

# <em>400&nbsp;$/h</em> za nauczenie AI swojego zawodu. Bierzecie?

<div class="q2">Czy głos i&nbsp;styl twórcy to jego własność?</div>

<!--
[PROWADZĄCY 2 · ok. 2:30 dyskusji]
- Ręce w górę: kto by wziął? (zwykle większość) → „a jeśli to Wasz ostatni kontrakt w tym zawodzie?”
- Argument „i tak ktoś to zrobi” → dylemat więźnia całej profesji
- Własność stylu: prawo autorskie chroni utwory, nie styl; głos = dobro osobiste w PL (k.c. art. 23)?
- Off Radio Kraków: czy zmarła poetka może „udzielić wywiadu”?
-->

---

<!-- _class: p2 t-fiz ph -->

![bg left:40%](img/photos/waymo.jpg)

<div class="kicker">Waymo · robotaksówki</div>

# 10× więcej kursów w&nbsp;2 lata

<div class="colchart" style="--n:5; gap:16px; padding:0 4px">
<div class="cc"><div class="area"><div class="bar g" style="height:5%"><div class="val" style="font-size:25px">50k</div></div></div><div class="nm">V 2024</div></div>
<div class="cc"><div class="area"><div class="bar g" style="height:10%"><div class="val" style="font-size:25px">100k</div></div></div><div class="nm">VIII 2024</div></div>
<div class="cc"><div class="area"><div class="bar" style="height:25%"><div class="val" style="font-size:25px">250k</div></div></div><div class="nm">IV 2025</div></div>
<div class="cc"><div class="area"><div class="bar c" style="height:50%"><div class="val" style="font-size:25px">500k</div></div></div><div class="nm">III 2026</div></div>
<div class="cc"><div class="area"><div class="bar h" style="height:98%"><div class="val" style="font-size:25px">1 mln</div></div></div><div class="nm">cel XII 2026</div></div>
</div>
<div class="muted" style="font-size:21px">płatne kursy tygodniowo · 10 miast w&nbsp;USA (III 2026)</div>

<div class="credit">Fot.: Waymo, San Francisco 2023 · Dllu, CC BY 4.0, Wikimedia Commons</div>

<div class="src"><img class="sl" src="img/logos/fav_techcrunch_com.png">TechCrunch (20.08.2024; 27.02.2025; 27.03.2026); <img class="sl" src="img/logos/fav_bloomberg_com.png">Bloomberg (11.02.2026) – cel 1&nbsp;mln/tydz.</div>

<!--
[PROWADZĄCY 2 · ok. 1:00]
- Jak czytać: płatne przejazdy tygodniowo; ostatni słupek kreskowany = CEL firmy, nie wynik
- 10 miast: m.in. SF, LA, Phoenix, Austin, Atlanta, a od II 2026 Dallas, Houston, San Antonio, Orlando
- Flota ok. 3–4 tys. aut (różne źródła)
- Kierowca to największy koszt taksówki → ekonomia jest bezlitosna
- Kontekst: kierowca to jeden z najpopularniejszych zawodów dla mężczyzn bez dyplomu w USA
- Czy cel 1 mln osiągnięto — w momencie przygotowania (XII 2026) brak potwierdzenia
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
[PROWADZĄCY 2 · ok. 1:00]
- NYT: zespół robotyki Amazona szacuje, że do 2027 uniknie zatrudnienia 160 tys., do 2033 – 600 tys.
- „Nie zatrudnić” ≠ „zwolnić” → ten sam mechanizm co u juniorów!
- Dokumenty sugerowały unikanie słów „automatyzacja”, „AI” w komunikacji (wg NYT)
- Amazon: dokument jednego zespołu, niekompletny
- Paradoks 300 tys. sezonowych: popyt na ludzi w szczycie wciąż ogromny
-->

---

<!-- _class: p2 t-fiz -->

# Humanoidy: dużo filmików,<br><b>mało etatów</b>

<div style="flex:1; display:grid; grid-template-columns: 290px 290px 1fr; gap:30px; margin-top:10px; min-height:0">
<div style="background:url(img/photos/unitree.jpg) center/cover; border-radius:12px"></div>
<div style="background:url(img/photos/optimus.jpg) center 30%/cover; border-radius:12px"></div>
<div class="facts" style="justify-content:center; gap:30px">
<div><img src="img/logos/bmw.svg"><span><b>Figure × BMW</b>: 11&nbsp;miesięcy w&nbsp;fabryce</span></div>
<div><img src="img/logos/fav_unitree_com.png"><span><b>Unitree, AgiBot</b>: po 5&nbsp;tys. robotów w&nbsp;2025</span></div>
<div><img src="img/logos/tesla.svg"><span><b>Tesla Optimus</b>: dopiero „pierwsze linie”</span></div>
</div>
</div>

<div class="credit">Fot.: Unitree G1 · Mark, CC BY 4.0; Tesla Optimus · Steve Jurvetson, CC BY 2.0; Wikimedia Commons</div>

<div class="src">BMW Group, The Robot Report (2025–2026); IDTechEx (2025); Tesla, telekonferencja wynikowa za II kw. 2026, za: Interesting Engineering, „The Humanoid Robot Reality Check” (VII 2026)</div>

<!--
[PROWADZĄCY 2 · ok. 0:45]
- Fizyczna praca to dziś najbezpieczniejsza przystań — ale na jak długo?
- BMW: Figure 02 → Figure 03, pilotaż w Lipsku do końca 2026
- Chiny prowadzą w wolumenie (Unitree, AgiBot), Tesla nie pokazała zweryfikowanej produkcji
- Moravec: to, co łatwe dla ludzi (ręce, chodzenie), jest trudne dla maszyn
- Dlatego hydraulik bezpieczniejszy niż prawnik (na razie)
-->

---

<!-- _class: p2 t-fiz -->

# AI tworzy pracę… <b>w&nbsp;kasku</b>

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>2026, r/r</b></span><span><img src="img/icons/banknote-m.svg">wzrost stawek w&nbsp;ogłoszeniach, USA</span><span><img src="img/logos/indeed.svg">Indeed Hiring Lab</span></div>

<div class="hbar noimg tight" style="grid-template-columns: 340px 1fr 80px; gap:14px 16px; margin-top:12px">
<span class="nm">Wszystkie zawody w&nbsp;USA</span><div class="b"><i class="g" style="width:24%"></i></div><span class="v">2,4%</span>
<span class="nm">Budownictwo ogółem</span><div class="b"><i class="g" style="width:34%"></i></div><span class="v">3,4%</span>
<span class="nm">Elektrycy</span><div class="b"><i style="width:46%"></i></div><span class="v">4,6%</span>
<span class="nm">Elektrycy czeladnicy</span><div class="b"><i style="width:66%"></i></div><span class="v">6,6%</span>
<span class="nm">Praktykanci elektryczni</span><div class="b"><i style="width:82%"></i></div><span class="v">8,2%</span>
<span class="nm">Elektrycy komercyjni</span><div class="b"><i class="c" style="width:99%"></i></div><span class="v">9,9%</span>
</div>

<div class="grow"><div class="cap2" style="text-align:left">Prace instalacyjne w&nbsp;centrach danych: stawki godzinowe <b>ok.&nbsp;42% wyższe</b>.</div></div>

<div class="src"><img class="sl" src="img/logos/indeed.svg">Indeed Hiring Lab (S. Puri), za: Insurance Journal / Bloomberg (8.07.2026); Indeed Hiring Lab, „Hiring for the data center build-out” (14.07.2026); Associated Builders and Contractors (2026)</div>

<!--
[PROWADZĄCY 2 · ok. 1:00]
- Najbardziej namacalny „nowy popyt” z AI: budowa centrów danych
- Elektrycy: najtrudniejszy zawód do obsadzenia w budownictwie (potem HVAC, monterzy rur, spawacze)
- Co roku ok. 20 tys. elektryków przechodzi na emeryturę, 1/3 ma 50–70 lat
- Meta: 115 mln $ na program szkoleń „America’s Workforce Academy”
- Brookings (Muro): boom budowlany jest przejściowy, potem mniejsze zatrudnienie operacyjne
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
[PROWADZĄCY 2 · ok. 1:00]
- NSC: jesień 2025 −8,1% r/r, wiosna 2026 −8,4% na 4-letnich uczelniach
- Rośnie: inżynieria mechaniczna, elektryczna, kierunki medyczne, nowe kierunki „AI”
- Uwaga: przyczynowość niepewna (rocznik 2026 wybierał kierunek w 2022)
- Zety: ankieta komercyjna, n=1000 — traktować jako sygnał nastrojów
- Dla nas, studentów informatyki, to temat bardzo osobisty
-->

---

<!-- _class: q p2 t-fiz -->

<div class="lab"><i class="sh ci"></i><i class="sh sq gd"></i><i class="sh tr w"></i></div>

# Elektryk czy programista? <em>Co doradzicie 15-latkowi?</em>

<div class="q2">Kto z&nbsp;Was wybrałby dziś inny kierunek?</div>

<!--
[PROWADZĄCY 2 · ok. 2:30 dyskusji]
- Pytanie osobiste → odpowiedzi szczere, zacznij od siebie
- Argumenty za elektrykiem: popyt, płace, Moravec, centra danych
- Przeciw: roboty (humanoidy), boom budowlany przejściowy, praca fizyczna niszczy zdrowie
- Programista: AI pisze kod, ale ktoś musi go projektować, odpowiadać za niego, wdrażać
- Może nie „albo-albo”: elektryk + AI, programista + domena
-->

---

<!-- _class: p2 t-zysk -->

# Produktywność rośnie,<br><b>udział płac rekordowo niski</b>

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>1950 vs&nbsp;III kw. 2026</b></span><span><img src="img/icons/database-m.svg">sektor pozarolniczy, USA</span><span><img src="img/logos/bls.png">BLS</span></div>

<div class="grow">
<div class="share">
<div class="nm">początek lat 50.<small>szczyt udziału płac</small></div><div class="bar"><div class="w" style="width:65%">65% pracownicy</div><div class="k" style="width:35%">35% kapitał</div></div>
<div class="nm">III kw. 2026<small>najniżej od 1947 r.</small></div><div class="bar"><div class="w c" style="width:52.7%">52,7%</div><div class="k" style="width:47.3%">47,3% kapitał</div></div>
</div>
<div class="cap2" style="margin-top:38px;text-align:left; max-width:none">W&nbsp;tym samym kwartale produktywność: <b>+4,9%</b>, najwięcej od 2020&nbsp;r.</div>
</div>

<div class="src"><img class="sl" src="img/logos/bls.png">BLS, „Productivity and Costs, Third Quarter 2026, Revised” (8.12.2026) · <img class="sl" src="img/logos/indeed.svg">Indeed Hiring Lab, „Q1 2026 Productivity and Costs Release” (7.05.2026) – poziom z&nbsp;lat 50.</div>

<!--
[PROWADZĄCY 2 · ok. 1:15] — kluczowy slajd części II
- Udział płac (labor share) = jaka część wytworzonej wartości trafia do pracowników jako wynagrodzenia
- BLS: 52,7% w III kw. 2026 = najniżej w serii od 1947
- Indeed: z ok. 65% na początku lat 50.
- Produktywność +4,9% (annualizowana, kw/kw), r/r +2,4%
- Indeed: zyski z produktywności mogą płynąć do inwestorów, nie do pracowników
- Ostrożnie: AI to nie jedyna przyczyna (globalizacja, koncentracja rynku, słabsze związki)
- Paralela historyczna: „pauza Engelsa” 1790–1840 — wzrost bez wzrostu płac
-->

---

<!-- _class: p2 t-zysk -->

<div class="center">
<div class="chips"><span class="chip"><img src="img/logos/fav_pwc_com.png">PwC · miliard ogłoszeń, 27 krajów</span></div>
<div class="big">+62%</div>
<div class="cap">wyższe płace na stanowiskach<br>wymagających <span class="c">umiejętności AI</span></div>
<div class="stats3" style="margin-top:30px">
<div><div class="n">57%</div><div class="l">premia rok wcześniej</div></div>
<div><div class="n c">do 118%</div><div class="l">premia w&nbsp;dobrach konsumpcyjnych</div></div>
<div><div class="n t">16%</div><div class="l">sektor publiczny</div></div>
</div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_pwc_com.png">PwC, „2026 Global AI Jobs Barometer” (2026); premia płacowa = różnica stawek w&nbsp;ogłoszeniach wymagających umiejętności AI vs&nbsp;tych samych zawodach bez nich</div>

<!--
[PROWADZĄCY 2 · ok. 0:45]
- Druga strona medalu: kto umie AI, ten zarabia więcej
- Ogłoszenia wymagające konkretnych umiejętności AI rosną 69% vs 9% rynek ogółem
- PwC: produktywność rośnie o 40% szybciej w branżach najbardziej narażonych na AI
- Uwaga: PwC sprzedaje doradztwo AI; to dane z ogłoszeń (deklarowane stawki)
- Wniosek: AI nie musi zabierać pracy, by rozwarstwiać płace
-->

---

<!-- _class: p2 t-zysk -->

# Kto naprawdę zyskuje na AI w&nbsp;pracy?

<div class="grow">

<div class="cards" style="--n:2; margin-top:22px">
<div class="card top-t"><div class="hd"><img src="img/icons/message-circle-question-t.svg">Call center, USA</div><div class="stats" style="justify-content:flex-start; gap:40px"><div class="stat" style="align-items:flex-start"><div class="n sm">+14%</div><div class="l">średnio</div></div><div class="stat" style="align-items:flex-start"><div class="n sm">+34%</div><div class="l">najmniej doświadczeni</div></div></div><p class="muted" style="margin-top:18px">Najlepsi bez zmian.<br>AI uczy nowicjuszy.</p></div>
<div class="card top-c"><div class="hd"><img src="img/icons/globe-c.svg">Dania, 25&nbsp;tys. pracowników</div><div class="stats" style="justify-content:flex-start; gap:40px"><div class="stat" style="align-items:flex-start"><div class="n sm c">≈ 0</div><div class="l">wpływ na zarobki</div></div><div class="stat" style="align-items:flex-start"><div class="n sm g" style="color:var(--ink)">~3%</div><div class="l">oszczędności czasu</div></div></div><p class="muted" style="margin-top:18px">Chatboty są wszędzie.<br>Portfele bez zmian.</p></div>
</div>

</div>

<div class="src"><img class="sl" src="img/logos/fav_qje.png">E. Brynjolfsson, D. Li, L. Raymond, „Generative AI at Work”, <i>QJE</i> 140(2), 2025 · <img class="sl" src="img/logos/fav_nber_org.png">A. Humlum, E. Vestergaard, „Large Language Models, Small Labor Market Effects”, NBER WP 33777 (2025)</div>

<!--
[PROWADZĄCY 2 · ok. 1:00]
- Lewa: eksperyment naturalny w firmie (wprowadzanie asystenta stopniowo)
  - AI „wyrównuje w górę”: nowicjusze zyskują najwięcej
  - ale: czy firma potrzebuje doświadczonych, skoro nowicjusz + AI wystarczy? → presja na płace
- Prawa: duńskie dane administracyjne + ankiety (2023–2024)
  - efekt na zarobki i godziny: statystycznie zero (wykluczają efekty > ok. 1%)
  - oszczędność czasu ok. 2,8%
- Wniosek: zysk produktywności nie trafia automatycznie do pracownika
-->

---

<!-- _class: p2 t-zysk -->

# Polacy używają AI.<br><b>Polskie firmy prawie wcale.</b>

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>2025</b></span><span><img src="img/icons/building-2-m.svg">% firm używających AI</span><span><img src="img/logos/fav_ec_europa.eu.png">Eurostat</span></div>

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
[PROWADZĄCY 2 · ok. 1:00]
- Eurostat: firmy z min. 10 pracownikami, które używają co najmniej jednej technologii AI
- Polska 8,4% = przedostatnie miejsce w UE (za nami tylko Rumunia), średnia UE 20%
- 2024: Polska 5,9% (też przedostatnia)
- GUS 2026: prawie 40% Polaków używa AI (ChatGPT itd.), +17 pp w rok
- Interpretacja: ludzie używają AI „na własną rękę”, firmy tego nie organizują
  → szansa (mniej szoku) czy zagrożenie (spóźnimy się z produktywnością)?
- Dane Eurostatu za 2026 jeszcze niedostępne (XII 2026)
-->

---

<!-- _class: p2 t-zysk -->

# Strach rośnie najszybciej wśród <b>najmłodszych</b>

<div class="dl"><span><img src="img/icons/calendar-m.svg"><b>2024 → VI 2026</b></span><span><img src="img/icons/users-m.svg">„AI = mniej miejsc pracy za 20 lat”, USA</span><span><img src="img/logos/fav_pewresearch_org.png">Pew, n&nbsp;=&nbsp;3&nbsp;488</span></div>

<div class="grow">
<div class="dmb">
<div class="nm">Wszyscy</div><div class="track" style="--a:64;--b:71"><i class="d1"></i><i class="d2"></i><span class="l1">64%</span><span class="l2">71%</span></div>
<div class="nm" style="color:var(--c)">18–29 lat</div><div class="track" style="--a:61;--b:73"><i class="d1"></i><i class="d2"></i><span class="l1">61%</span><span class="l2">73%</span></div>
<div class="nm">30–49 lat</div><div class="track" style="--a:66;--b:74"><i class="d1"></i><i class="d2"></i><span class="l1">66%</span><span class="l2">74%</span></div>
<div class="nm">50–64 lata</div><div class="track" style="--a:69;--b:72"><i class="d1"></i><i class="d2"></i><span class="l1">69%</span><span class="l2">72%</span></div>
<div class="nm">65+</div><div class="track" style="--a:58;--b:63"><i class="d1"></i><i class="d2"></i><span class="l1">58%</span><span class="l2">63%</span></div>
</div>
<div class="chips left" style="margin:22px 0 0 214px; font-size:21px; gap:26px"><span style="display:inline-flex;gap:8px;align-items:center"><i style="width:14px;height:14px;border-radius:50%;background:var(--sand);display:inline-block"></i>2024</span><span style="display:inline-flex;gap:8px;align-items:center"><i style="width:14px;height:14px;border-radius:50%;background:var(--c);display:inline-block"></i>2026</span><span class="muted">Tylko 5% uważa, że miejsc pracy będzie więcej.</span></div>
</div>

<div class="src"><img class="sl" src="img/logos/fav_pewresearch_org.png">Pew Research Center, „Young adults in the U.S. are increasingly wary of AI…” (18.08.2026); ankieta 22–28.06.2026, n&nbsp;=&nbsp;3&nbsp;488</div>

<!--
[PROWADZĄCY 2 · ok. 0:45]
- Jak czytać: szara kropka = 2024, pomarańczowa = 2026; odcinek = zmiana
- Największy skok: 18–29 lat (+12 pp) → młodzi doganiają starszych w pesymizmie
- Polityka: Demokraci 58% → 75% (+17 pp), Republikanie ~70% → 68%: pierwszy raz Demokraci bardziej pesymistyczni
- 52% dorosłych: „bardziej zaniepokojeni niż podekscytowani” AI (37% w 2021)
- Pew XII 2026: prawie 3/4 uważa, że AI rozwija się za szybko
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
[PROWADZĄCY 2 · ok. 2:30 dyskusji]
- Głosowanie rękami: A / B / C → potem poproś o uzasadnienie po jednej osobie z każdej grupy
- C: argument „AI trenowane na wspólnym dorobku ludzkości (internet, książki)” → fundusz majątkowy, dywidenda obywatelska (Alaska Permanent Fund)
- B: Keynes i 15-godzinny tydzień; eksperymenty z 4-dniowym tygodniem
- A: bez zysków nie ma inwestycji w AI (setki mld $ na centra danych)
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
[PROWADZĄCY 2 · ok. 1:00]
- Maj 2025: Leon XIV wprost tłumaczy wybór imienia: Leon XIII odpowiadał na rewolucję przemysłową, dziś mamy kolejną — AI
- Encyklika podpisana 15.05.2026 = 135. rocznica Rerum novarum
- Postulaty: „prymat ludzkiej pracy”, ochrona praw pracowników, regulacja przeciw nierównościom, dane AI nie tylko w prywatnych rękach
- Niezależnie od poglądów religijnych: 1,4 mld wiernych, głos moralny w debacie
-->

---

<!-- _class: p2 t-co -->

# Co może zrobić polityka?

<div class="grow">

<div class="cards lg" style="--n:3; gap:24px">
<div class="card"><div class="hd"><img src="img/icons/hand-coins-t.svg">Dochód podstawowy</div><p>1&nbsp;000&nbsp;$/mies. przez 3&nbsp;lata: <b>−1,3&nbsp;h</b> pracy tygodniowo</p></div>
<div class="card"><div class="hd"><img src="img/icons/percent-t.svg">Podatek od AI</div><p>Projekt w&nbsp;Kongresie USA: podatek od tokenów rośnie wraz z&nbsp;bezrobociem</p></div>
<div class="card"><div class="hd"><img src="img/icons/piggy-bank-t.svg">Fundusz dla pracowników</div><p>Sen. Kelly: fundusz z&nbsp;podatków od AI na przekwalifikowanie</p></div>
<div class="card"><div class="hd"><img src="img/icons/landmark-t.svg">Fundusz majątkowy</div><p>Sen. Sanders: 50% akcji firm AI w&nbsp;funduszu publicznym</p></div>
<div class="card"><div class="hd"><img src="img/icons/scale-t.svg">AI Act (UE)</div><p>AI w&nbsp;rekrutacji = system <b>wysokiego ryzyka</b></p></div>
<div class="card"><div class="hd"><img src="img/icons/hourglass-t.svg">Krótszy tydzień pracy</div><p>Sen. Sanders: 32&nbsp;h tygodniowo, bo AI podnosi produktywność</p></div>
</div>

</div>

<div class="src"><img class="sl" src="img/logos/fav_nber_org.png">E. Vivalt i&nbsp;in., NBER WP 32719 (2024) · H.R. 10044, za: Fortune (1.09.2026) · KJZZ (25.09.2026) · AP (18.06.2026) · Thirty-Two Hour Workweek Act (2024) · <img class="sl" src="img/logos/fav_brookings_edu.png">Brookings, „AI workforce policy framework” (2026) · Rozp. (UE) 2024/1689, zał. III</div>

<!--
[PROWADZĄCY 2 · ok. 1:15]
- UBI: OpenResearch (finansowany m.in. przez Sama Altmana), 1000 osób × 1000 $/mies., grupa kontrolna 50 $/mies., 2020–2023
  - zatrudnienie −2 pp, pracujący −1,3 h/tydz.; młodzi przesunęli czas na naukę
- Podatek od tokenów: AI Tax and Work Protection Act (H.R. 10044, VIII 2026), Casar, Foushee, Jacobs; stawka zależy od poziomu bezrobocia
- Kelly (IX 2026): AI Horizon Fund finansowany trzema podatkami akcyzowymi od AI; przekwalifikowanie zwalnianych
- Brookings: federalna odpowiedź to „zupa, a nie plan”
- AI Act: załącznik III pkt 4 — zatrudnienie i zarządzanie pracownikami = wysokie ryzyko
- Sanders (VI 2026): jednorazowy podatek 50% płacony akcjami największych firm AI → fundusz publiczny, dywidenda ok. 1000 $/os. (szacunek jego biura)
- Sanders (2024): ustawa o 32-godzinnym tygodniu pracy, uzasadniana m.in. wzrostem produktywności dzięki AI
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
<span style="position:absolute; left:21%; top:36px; font-size:25px; font-weight:700; transform:translateX(-50%)">4,2% dziś</span>
<span style="position:absolute; left:75%; top:36px; font-size:25px; font-weight:700; color:var(--c); transform:translateX(-50%)">10–20% prognoza</span>
<span style="position:absolute; right:0; top:-12px; font-size:22px; color:var(--mute)">20%</span>
</div></div>

</div>

<div class="src"><img class="sl" src="img/logos/fav_axios_com.png">Axios, „Behind the Curtain: A&nbsp;white-collar bloodbath” (28.05.2025) · <img class="sl" src="img/logos/fav_fortune_com.png">Fortune (24.07.2026), stopa bezrobocia BLS za VI 2026</div>

<!--
[PROWADZĄCY 2 · ok. 1:00]
- Amodei: maj 2025, Axios; okno 1–5 lat = do 2030
- Wymienione branże: technologia, finanse, prawo, doradztwo
- Dziś: 4,2% (VI 2026), Anthropic’s McCrory: brak istotnego wzrostu
- Ale: Amodei i McCrory zgadzają się, że juniorzy w narażonych zawodach są najbardziej zagrożeni
- Oś: 0–20%; kreskowany obszar = przedział prognozy
- Zapowiedź finałowego pytania
-->

---

<!-- _class: q p2 t-co -->

<div class="lab"><i class="sh ci"></i><i class="sh sq gd"></i><i class="sh tr w"></i></div>

# Rok 2030. <em>Kto miał rację?</em>

<div class="vote">
<div><b>A</b>Amodei: masowe bezrobocie w&nbsp;biurach</div>
<div><b>B</b>Komisja z&nbsp;1966: ból, ale nowe zawody</div>
<div><b>C</b>Sceptycy: AI to kolejny Excel</div>
</div>

<div class="q2">Jesteście ministrem pracy. Co robicie najpierw?</div>

<!--
[PROWADZĄCY 2 · ok. 3:00 dyskusji]
- Głosowanie rękami, zapisz wynik na tablicy/w notatce
- Poproś 2–3 osoby o „pierwszą decyzję ministra”
- Jeśli czas: porównaj z wynikami Pew (71% spodziewa się mniej pracy)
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

<!--
[PROWADZĄCY 2 · ok. 1:00]
- Krótko, bez czytania
- Możesz wrócić do „dwóch prawd” ze slajdu 2: obie prawdziwe, bo mierzą co innego
-->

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

**Zdjęcia:** Wikimedia Commons (domena publiczna, CC BY, CC BY-SA, autorzy podani na slajdach). **Loga:** Simple Icons, favikony serwisów źródłowych. **Ikony:** Lucide.
