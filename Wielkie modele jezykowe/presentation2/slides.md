---
marp: true
theme: default
paginate: true
size: 16:9
lang: pl
title: Programista w erze modeli językowych
style: |
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;600;700&display=swap');
  :root {
    --bg: #F5F3F8; --ink: #1E1A2B; --mute: #6C6878; --line: #E4DFEA; --dark: #1F1640;
    --blue: #5B3A99; --bluesoft: #E8E1F4; --orange: #D4537E; --orangesoft: #F9DDE6;
  }
  section {
    background: var(--bg); color: var(--ink);
    font-family: 'Inter', 'Helvetica Neue', sans-serif; font-size: 26px; line-height: 1.4;
    padding: 64px 80px 96px;
    display: flex; flex-direction: column; justify-content: flex-start;
  }
  /* section progress bar: 5 parts of the talk */
  section::before { content: ""; display: block; position: absolute; top: 0; left: 0; width: 100%; height: 7px; z-index: 1;
    background: linear-gradient(90deg, var(--blue) 0 var(--p, 0%), var(--line) var(--p, 0%) 100%); }
  section.s1 { --p: 20%; } section.s2 { --p: 40%; } section.s3 { --p: 60%; } section.s4 { --p: 80%; } section.s5 { --p: 100%; }
  section::after { font-family: 'JetBrains Mono', monospace; font-size: 11px; font-weight: 600; color: var(--mute); right: 80px; bottom: 22px; }

  h1 { font-size: 44px; font-weight: 800; letter-spacing: -0.025em; line-height: 1.14; margin: 0 0 18px; color: var(--ink); }
  h1 em { font-style: normal; color: var(--blue); text-decoration: underline; text-decoration-thickness: .09em; text-underline-offset: .16em; text-decoration-color: rgba(91,58,153,.35); text-decoration-skip-ink: auto; }
  h1 b, h1 strong { color: var(--orange); font-weight: 800; text-decoration: underline; text-decoration-thickness: .09em; text-underline-offset: .16em; text-decoration-color: rgba(212,83,126,.38); text-decoration-skip-ink: auto; }
  p { margin: 0; text-wrap: pretty; }
  h1, .cap, .cap2, .l, .quote, .who, .tl .s, .tl .t, .card li, .dl { text-wrap: balance; }
  .dl { align-self: flex-start; display: inline-grid; grid-template-columns: 16px auto; column-gap: 9px; row-gap: 2px; align-items: center; margin: -2px 0 8px; padding: 6px 14px 6px 12px; background: var(--bluesoft); border-left: 3px solid var(--blue); border-radius: 0 8px 8px 0; font-size: 13px; line-height: 1.3; color: var(--mute); }
  .dl span { display: contents; }
  .dl .when { font-family: 'JetBrains Mono', monospace; font-size: 12.5px; font-weight: 700; letter-spacing: .03em; color: var(--blue); }
  .dl img { width: 14px; height: 14px; }
  .dl .from { font-size: 13px; }
  .muted { color: var(--mute); }
  .center { flex: 1; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; }
  .fig { flex: 1; display: flex; align-items: center; justify-content: center; }

  /* source footer */
  .src { position: absolute; left: 80px; right: 140px; bottom: 22px; display: flex; align-items: center; gap: 8px; font-size: 11.5px; line-height: 1.3; color: var(--mute); }
  .src::before { content: "ŹRÓDŁO"; flex: none; font-family: 'JetBrains Mono', monospace; font-size: 9px; font-weight: 700; letter-spacing: .1em; background: transparent; color: var(--ink); border: 1px solid var(--ink); padding: 1px 5px; border-radius: 3px; }
  .src img.sl { flex: none; height: 14px; width: auto; }
  .src img.sl.wm { height: 10px; }

  /* hero numbers & stats */
  .big { font-size: 176px; font-weight: 900; letter-spacing: -0.055em; line-height: 1; color: var(--blue); }
  .big.o { color: var(--orange); }
  .cap { font-size: 30px; font-weight: 600; margin-top: 18px; max-width: 920px; letter-spacing: -0.01em; }
  .cap2 { font-size: 21px; color: var(--mute); margin-top: 14px; max-width: 920px; }
  .stats { display: flex; gap: 70px; justify-content: center; align-items: flex-start; }
  .stat { text-align: center; max-width: 380px; display: flex; flex-direction: column; align-items: center; }
  .stat .n { white-space: nowrap; font-size: 100px; font-weight: 900; letter-spacing: -0.045em; line-height: 1; color: var(--blue); }
  .stat .n.sm { font-size: 78px; }
  .stat .n.o { color: var(--orange); } .stat .n.g { color: #B8B4C0; }
  .stat .l { font-size: 21px; margin-top: 12px; color: var(--ink); }
  .arrow { font-size: 60px; color: #CBC7D2; align-self: center; }
  .ico { width: 64px; height: 64px; border-radius: 50%; background: var(--bluesoft); display: flex; align-items: center; justify-content: center; margin-bottom: 18px; flex: none; }
  .ico img { width: 32px; height: 32px; }
  .ico.o { background: var(--orangesoft); } .ico.g { background: #EAE7EF; }

  /* chips: logo + name labelling a visual */
  .chips { display: flex; gap: 12px; justify-content: center; align-items: center; margin-bottom: 26px; }
  .chips.left { justify-content: flex-start; margin: 0 0 4px; font-size: 18px; color: var(--mute); }
  .chip { display: inline-flex; align-items: center; gap: 10px; background: #fff; border: 1px solid var(--line); border-radius: 999px;
          padding: 8px 18px 8px 12px; font-size: 19px; font-weight: 600; color: var(--ink); box-shadow: 0 4px 14px rgba(30,26,43,.06); }
  .chip img { height: 24px; width: auto; } .chip img.wm { height: 18px; }

  /* timeline */
  .tl { display: grid; grid-template-columns: repeat(var(--n), 1fr); margin-top: 40px; position: relative; }
  .tl::before { content: ""; position: absolute; left: 0; right: 0; top: 47px; height: 3px; background: linear-gradient(90deg, var(--line), var(--blue)); border-radius: 2px; }
  .tl > div { padding-right: 14px; position: relative; }
  .tl .y { font-family: 'JetBrains Mono', monospace; font-size: 16px; font-weight: 700; color: var(--mute); height: 34px; }
  .tl .d { width: 18px; height: 18px; border-radius: 50%; background: var(--blue); border: 4px solid var(--bg); margin: 1px 0 18px -4px; position: relative; }
  .tl .hot .d { background: var(--orange); }
  .tl .hot .y { color: var(--orange); }
  .tl .ic { display: flex; gap: 8px; align-items: center; height: 30px; margin-bottom: 10px; }
  .tl .ic img { height: 26px; width: auto; }
  .tl .t { font-size: 19px; font-weight: 800; line-height: 1.2; }
  .tl .s { font-size: 15px; color: var(--mute); margin-top: 6px; line-height: 1.3; }

  /* bar list with logos */
  .hbar { display: grid; grid-template-columns: 30px 250px 1fr 80px; gap: 13px 16px; align-items: center; margin-top: 18px; padding-right: 20px; }
  .hbar img { height: 28px; width: 28px; object-fit: contain; }
  .hbar .nm { font-size: 22px; font-weight: 600; }
  .hbar .sub { font-size: 20px; color: var(--mute); padding-left: 4px; }
  .hbar .b { height: 30px; } .hbar .b i { display: block; height: 100%; background: var(--blue); border-radius: 0 6px 6px 0; }
  .hbar .b i.lt { background: #C5B6E3; }
  .hbar .b i.rng { background: linear-gradient(90deg, var(--blue) 66.6%, transparent 66.6%), repeating-linear-gradient(45deg, var(--blue) 0 3px, #D3C8EB 3px 8px); }
  .hbar .v { font-size: 21px; font-weight: 800; }
  .hbar .gap { grid-column: 1 / -1; height: 6px; }

  /* command lines */
  .cmds { display: flex; flex-direction: column; gap: 16px; margin-top: 8px; width: 100%; }
  .cmds div { display: flex; align-items: center; gap: 22px; background: var(--dark); border-radius: 10px; padding: 16px 26px; box-shadow: 0 10px 30px rgba(30,26,43,.12); }
  .cmds img { height: 30px; width: 30px; object-fit: contain; background: #fff; border-radius: 8px; padding: 5px; box-sizing: content-box; }
  .cmds img.wm { width: 46px; height: 22px; padding: 9px 5px; }
  .cmds code { font-family: 'JetBrains Mono', monospace; font-size: 28px; color: #DDD6EE; background: none; }
  .cmds code b { color: #F4A3BF; font-weight: 700; }
  .chip img[src*="icons/"] { height: 20px; }

  /* column chart (SWE-bench) */
  .colchart { flex: 1; display: grid; grid-template-columns: repeat(5, 1fr); gap: 34px; padding: 6px 30px 0; margin-bottom: 18px; }
  .cc { display: flex; flex-direction: column; align-items: stretch; text-align: center; }
  .cc .area { flex: 1; display: flex; flex-direction: column; justify-content: flex-end; padding-top: 50px; border-bottom: 2px solid var(--ink); }
  .cc .val { position: absolute; left: 0; right: 0; top: -44px; font-size: 28px; font-weight: 800; letter-spacing: -0.02em; color: var(--ink); }
  .cc.top .val { color: var(--blue); font-size: 34px; top: -48px; }
  .cc .bar { position: relative; border-radius: 12px 12px 0 0; display: flex; justify-content: center; align-items: flex-start; padding-top: 12px; box-sizing: border-box; }
  .cc .bar span { width: 44px; height: 44px; border-radius: 50%; background: #fff; display: flex; align-items: center; justify-content: center; box-shadow: 0 4px 12px rgba(30,26,43,.12); }
  .cc .bar img { width: 26px; height: 26px; object-fit: contain; }
  .cc .nm { font-size: 18px; font-weight: 700; margin-top: 12px; line-height: 1.2; }
  .cc .dt { font-family: 'JetBrains Mono', monospace; font-size: 14px; font-weight: 600; color: var(--mute); margin-top: 4px; }
  .chip.sm { padding: 3px 12px 3px 8px; font-size: 15px; box-shadow: none; } .chip.sm img { height: 18px; }

  /* diverging bars (METR RCT) */
  .dvg { flex: 1; display: flex; flex-direction: column; justify-content: center; gap: 22px; margin-top: 4px; }
  .dvg .hd, .dvg .rw { display: grid; grid-template-columns: 250px 1fr 1fr; align-items: center; }
  .dvg .hd span { font-family: 'JetBrains Mono', monospace; font-size: 14px; font-weight: 700; color: var(--mute); text-transform: uppercase; letter-spacing: .06em; }
  .dvg .hd .l { text-align: right; padding-right: 14px; } .dvg .hd .r { padding-left: 14px; }
  .dvg .lab { font-size: 24px; font-weight: 700; line-height: 1.15; }
  .dvg .lab small { display: block; font-size: 16px; font-weight: 500; color: var(--mute); }
  .dvg .neg, .dvg .pos { height: 64px; display: flex; align-items: center; gap: 14px; }
  .dvg .neg { justify-content: flex-end; border-right: 2px solid var(--ink); }
  .dvg .pos i { display: block; height: 100%; background: #CBC7D2; border-radius: 0 10px 10px 0; }
  .dvg .neg i { display: block; height: 100%; background: var(--orange); border-radius: 10px 0 0 10px; }
  .dvg b { font-size: 30px; font-weight: 900; letter-spacing: -0.02em; color: var(--mute); }
  .dvg .hot { margin-top: 18px; } .dvg .hot b, .dvg .hot .lab { color: var(--orange); }

  /* cards */
  .cols { display: grid; grid-template-columns: 1fr 1fr; gap: 36px; margin-top: 16px; }
  .card { background: #fff; border: 1px solid var(--line); border-radius: 10px; padding: 24px 28px; box-shadow: 0 10px 30px rgba(30,26,43,.05); }
  .card h3 { margin: 0 0 12px; font-size: 22px; font-weight: 800; display: flex; align-items: center; gap: 10px; }
  .card h3 img { width: 28px; height: 28px; }
  .card ul { margin: 0; padding-left: 22px; font-size: 21px; line-height: 1.55; }
  .card.ok { border-top: 6px solid var(--blue); } .card.ok h3 { color: var(--blue); }
  .card.no { border-top: 6px solid var(--orange); } .card.no h3 { color: var(--orange); }
  .quote { font-size: 38px; font-weight: 700; line-height: 1.3; letter-spacing: -0.015em; max-width: 1040px; }
  .quote::before { content: "„"; color: var(--blue); }
  .quote::after { content: "”"; color: var(--blue); }
  .who { font-size: 20px; color: var(--mute); margin-top: 20px; }


  /* title & dividers */
  section.title, section.divider { color: #fff; justify-content: flex-end; padding-bottom: 96px;
    background-color: var(--dark); background-image: radial-gradient(rgba(255,255,255,.08) 1.5px, transparent 1.5px); background-size: 26px 26px; }
  section.divider { justify-content: center; align-items: center; text-align: center; padding: 64px 120px; background-color: #4A4262; background-image: none; }
  section.title::after, section.divider::after { display: none; }
  section.title::before { background: linear-gradient(90deg, var(--blue) 0 50%, var(--orange) 50% 100%); }
  section.cover { justify-content: center; padding: 80px 90px; background-image: radial-gradient(rgba(255,255,255,.07) 1.5px, transparent 1.5px), radial-gradient(circle at 82% 50%, rgba(122,86,196,.55), transparent 46%); background-size: 26px 26px, 100% 100%; }
  section.cover .wrap { display: grid; grid-template-columns: 1fr 330px; gap: 70px; align-items: center; }
  section.cover .meta { display: flex; gap: 14px; align-items: center; font-family: 'JetBrains Mono', monospace; font-size: 15px; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; color: #B3A6D6; margin-bottom: 34px; }
  section.cover .meta::before { content: ""; width: 44px; height: 3px; background: var(--orange); }
  section.cover h1 { font-size: 56px; line-height: 1.1; margin-bottom: 30px; }
  section.cover p { border-left: 3px solid var(--blue); padding-left: 18px; max-width: 700px; }
  section.cover .logos { display: grid; grid-template-columns: repeat(3, 90px); gap: 30px; }
  section.cover .logos span { width: 90px; height: 90px; border-radius: 24px; background: #fff; display: flex; align-items: center; justify-content: center; box-shadow: 0 12px 30px rgba(0,0,0,.28); }
  section.cover .logos span:nth-child(even) { background: #F5F3F8; transform: translateY(16px); }
  section.cover .logos img { width: 46px; height: 46px; object-fit: contain; }
  section.title h1 { color: #fff; font-size: 58px; font-weight: 900; max-width: 1060px; }
  section.title h1 em { color: #F4A3BF; text-decoration-color: var(--orange); text-decoration-thickness: .07em; }
  section.title p { color: #B9B2CC; font-size: 22px; }
  section.divider::before { background: linear-gradient(90deg, #B9A5E8 0 var(--p), rgba(255,255,255,.12) var(--p) 100%); }

  section.divider .dico { width: 104px; height: 104px; border-radius: 50%; background: rgba(255,255,255,.06); border: 1.5px solid rgba(255,255,255,.18); display: flex; align-items: center; justify-content: center; margin: 0 auto 38px; }
  section.divider .dico img { width: 46px; height: 46px; opacity: .9; }
  section.divider h1 { color: #F3F0F8; font-size: 68px; font-weight: 800; letter-spacing: -0.025em; max-width: 1000px; margin: 0 auto; }
  section.divider h1::after { content: ""; display: block; width: 56px; height: 4px; border-radius: 2px; background: var(--orange); opacity: .85; margin: 28px auto 24px; }
  section.divider p { color: #B8AFCC; font-size: 23px; font-weight: 500; max-width: 820px; margin: 0 auto; }

  /* sources list */
  section.refs { font-size: 13.5px; line-height: 1.4; padding-bottom: 50px; }
  section.refs h1 { font-size: 40px; }
  section.refs ol { margin: 0; padding-left: 26px; columns: 2; column-gap: 46px; }
  section.refs li { margin-bottom: 3px; break-inside: avoid; }
---

<!-- _class: title cover -->

<div class="wrap"><div>

<div class="meta">Wielkie modele językowe · grudzień 2026</div>

# Programista w&nbsp;erze modeli językowych: czy umiejętność <em>kodowania</em> jest jeszcze potrzebna?

<p>Praktyka stosowania LLM w&nbsp;pracy programistów: dane, badania, przypadki</p>

</div><div class="logos"><span><img src="img/logos/openai.png"></span><span><img src="img/logos/claude.svg"></span><span><img src="img/logos/githubcopilot.svg"></span><span><img src="img/logos/googlegemini.svg"></span><span><img src="img/logos/cursor.svg"></span><span><img src="img/logos/jetbrains.svg"></span><span><img src="img/logos/google.svg"></span><span><img src="img/logos/javascript.svg"></span><span><img src="img/logos/stackoverflow.svg"></span></div></div>

<!--
- ok. 30 min, 5 części
- pasek u góry = postęp
- źródła w stopkach, lista na końcu
- dane: stan na XII 2026
-->

---

<!-- _class: divider s1 -->

<div class="dico"><img src="img/icons/history-w.svg"></div>

# Krótka historia

<p>Od autouzupełniania do agentów: najważniejsze kamienie milowe</p>

<!--
- część 1: jak doszliśmy do agentów
-->

---

<!-- _class: s1 -->

# Od Transformera do agentów w&nbsp;9 lat

<div class="tl" style="--n:8">
<div><div class="y">2017</div><div class="d"></div><div class="ic"><img src="img/logos/google.svg"></div><div class="t">Transformer</div><div class="s">„Attention Is All You Need”</div></div>
<div><div class="y">2020</div><div class="d"></div><div class="ic"><img src="img/logos/openai.png"></div><div class="t">GPT-3</div><div class="s">175 mld parametrów, uczenie z&nbsp;kilku przykładów</div></div>
<div><div class="y">VI 2021</div><div class="d"></div><div class="ic"><img src="img/logos/githubcopilot.svg"></div><div class="t">GitHub Copilot</div><div class="s">pierwszy masowy asystent kodu (Codex)</div></div>
<div class="hot"><div class="y">XI 2022</div><div class="d"></div><div class="ic"><img src="img/logos/openai.png"></div><div class="t">ChatGPT</div><div class="s">AI trafia do wszystkich</div></div>
<div><div class="y">III 2023</div><div class="d"></div><div class="ic"><img src="img/logos/openai.png"></div><div class="t">GPT-4</div><div class="s">skok jakości w&nbsp;kodzie i&nbsp;rozumowaniu</div></div>
<div><div class="y">2024</div><div class="d"></div><div class="ic"><img src="img/logos/openai.png"><img src="img/logos/claude.svg"></div><div class="t">Rozumowanie i&nbsp;agenci</div><div class="s">o1, Claude 3.5 Sonnet, Devin</div></div>
<div class="hot"><div class="y">2025</div><div class="d"></div><div class="ic"><img src="img/logos/claude.svg"><img src="img/logos/openai.png"></div><div class="t">Agenci w&nbsp;terminalu</div><div class="s">Claude Code, Codex CLI, „vibe coding”</div></div>
<div><div class="y">2026</div><div class="d"></div><div class="ic"><img src="img/logos/openai.png"><img src="img/logos/claude.svg"><img src="img/logos/googlegemini.svg"></div><div class="t">Agenci na godziny</div><div class="s">GPT-5.5, Claude Opus 5 / 5.5, Gemini 3.5</div></div>
</div>

<div class="src">Vaswani i&nbsp;in. (2017); Brown i&nbsp;in. (2020); GitHub Blog (29.06.2021); OpenAI (30.11.2022, 14.03.2023); Cognition (III 2024); Anthropic, OpenAI, Google – ogłoszenia premier 2025–2026</div>

<!--
- fokus: ostatnie 4 lata
- 2021: podpowiadanie linijki
- 2025+: agent robi całe zadanie
- czyta repo, testuje, robi PR
-->

---

<!-- _class: s1 -->

<div class="center" style="align-items:flex-start; text-align:left">
<div class="quote" style="font-size:42px">Jest nowy rodzaj programowania, który nazywam <span style="color:var(--orange)">vibe coding</span>: całkowicie poddajesz się klimatowi […] i&nbsp;zapominasz, że kod w&nbsp;ogóle istnieje.</div>
<div class="who">Andrej Karpathy, wpis na X, 2 lutego 2025. W&nbsp;listopadzie 2025 „vibe coding” zostało słowem roku słownika Collinsa.</div>
</div>

<div class="src"><img class="sl" src="img/logos/x.svg">A. Karpathy, X (2.02.2025), tłum. własne; Collins Dictionary, Word of the Year 2025 (XI 2025)</div>

<!--
- Karpathy: współtwórca OpenAI
- sam: „do projektów na weekend”
- nie do produkcji
- wrócimy do tego w części 4
-->

---

<!-- _class: s1 -->

# AI rozwiązuje prawdziwe zgłoszenia z&nbsp;GitHuba: z <em>33%</em> do <strong>97%</strong> w&nbsp;dwa lata

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">VIII 2024 – IX 2026</span><span class="from"><img src="img/icons/database-g.svg">Vals.ai, OpenAI, Anthropic</span></div>

<div class="colchart">
<div class="cc"><div class="area"><div class="bar" style="height:33.2%;background:#E3DCF0"><div class="val">33,2%</div><span><img src="img/logos/openai.png"></span></div></div><div class="nm">GPT-4o</div><div class="dt">VIII 2024</div></div>
<div class="cc"><div class="area"><div class="bar" style="height:49.0%;background:#CFC3E8"><div class="val">49,0%</div><span><img src="img/logos/claude.svg"></span></div></div><div class="nm">Claude 3.5 Sonnet</div><div class="dt">X 2024</div></div>
<div class="cc"><div class="area"><div class="bar" style="height:62.3%;background:#B6A5DB"><div class="val">62,3%</div><span><img src="img/logos/claude.svg"></span></div></div><div class="nm">Claude 3.7 Sonnet</div><div class="dt">II 2025</div></div>
<div class="cc"><div class="area"><div class="bar" style="height:80.9%;background:#8D74C4"><div class="val">80,9%</div><span><img src="img/logos/claude.svg"></span></div></div><div class="nm">Claude Opus 4.5</div><div class="dt">XI 2025</div></div>
<div class="cc top"><div class="area"><div class="bar" style="height:97.0%;background:var(--blue)"><div class="val">97,0%</div><span><img src="img/logos/claude.svg"></span></div></div><div class="nm">Claude Opus 5</div><div class="dt">IX 2026</div></div>
</div>

<div class="src">OpenAI (VIII 2024, SWE-bench Verified); Anthropic – karty modeli (2024–2025); Vals.ai SWE-bench leaderboard (IX 2026). 23.02.2026 OpenAI przestało raportować ten benchmark (zanieczyszczenie danych treningowych).</div>

<!--
- SWE-bench Verified: 500 zadań
- prawdziwe issues z repo Pythona
- sukces = przechodzą testy
- dziś benchmark nasycony
- OpenAI: dane w zbiorach treningowych
- następcy: SWE-bench Pro, METR
-->

---

<!-- _class: s1 -->

# Długość zadań, które AI kończy z&nbsp;50% skutecznością, <strong>podwaja się co ~3,6 miesiąca</strong>

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">III 2023 – IX 2026</span><span class="from"><img src="img/icons/database-g.svg">METR, pomiary horyzontu czasowego, stan na XI 2026</span></div>

<div class="fig">

![h:356](img/metr_horizon.png)

</div>

<div class="src"><img class="sl" src="img/logos/metr.png">METR, „Measuring AI Ability to Complete Long Tasks” (III 2025); METR, „Q4 2026 capability update” (20.11.2026). Od 2026 nowy zestaw zadań (TH2); Claude Opus 5.5: 39&nbsp;h, 95% CI 12–1253&nbsp;h.</div>

<!--
- horyzont = czas zadania dla eksperta
- przy 50% skuteczności modelu
- III 2025: ok. 1 h
- XI 2026: ok. 40 h
- ogromny przedział ufności
- skala logarytmiczna!
-->

---

<!-- _class: s1 -->

# Finały ICPC 2025: AI <em>wygrywa</em> z&nbsp;najlepszymi drużynami studenckimi

<div class="center">
<div class="stats">
<div class="stat" style="max-width:460px"><div class="chips"><span class="chip"><img src="img/logos/openai.png">OpenAI</span></div><div class="n">12 / 12</div><div class="l">zadań rozwiązanych. Żadna drużyna ludzka nie rozwiązała wszystkich</div></div>
<div class="stat" style="max-width:460px"><div class="chips"><span class="chip"><img src="img/logos/googlegemini.svg">Gemini 2.5 Deep Think</span></div><div class="n o">zadanie C</div><div class="l">rozwiązane przez Gemini, a&nbsp;przez <b>żadną</b> z&nbsp;drużyn uniwersyteckich</div></div>
</div>
<div class="cap2" style="margin-top:36px">Haczyk: to zamknięte zadania z&nbsp;jednoznaczną oceną. Praca w&nbsp;wieloletnim repozytorium wygląda zupełnie inaczej.</div>
</div>

<div class="src"><img class="sl" src="img/logos/google.svg">Google DeepMind, „Gemini achieves gold-medal level at the ICPC World Finals”, 17.09.2025; OpenAI, komunikat z&nbsp;17.09.2025 (Baku)</div>

<!--
- Baku, IX 2025, 5 godzin
- modele poza oficjalną klasyfikacją
- algorytmika praktycznie „rozwiązana”
- ale: jasne zadanie, jasna ocena
- repozytoria to inna gra (część 4)
-->

---

<!-- _class: divider s2 -->

<div class="dico"><img src="img/icons/building-2-w.svg"></div>

# AI w&nbsp;przemyśle i&nbsp;biznesie

<p>Od pierwszych eksperymentów do „75% nowego kodu”</p>

<!--
- część 2: firmy i pieniądze
-->

---

<!-- _class: s2 -->

<div class="center">
<div class="chips"><span class="chip"><img src="img/logos/amazon.png" class="wm">Q Developer</span><span class="chip"><img src="img/logos/openjdk.svg">Java</span></div>
<div class="big">4 500</div>
<div class="cap">lat pracy programistów zaoszczędził według Amazona agent Q&nbsp;Developer przy przenoszeniu wewnętrznych aplikacji na Javę&nbsp;17</div>
<div class="cap2">Ponad połowa produkcyjnych systemów Javy w&nbsp;Amazonie zaktualizowana w&nbsp;niecałe 6&nbsp;miesięcy. Jedna aplikacja: średnio z&nbsp;50 dni pracy do kilku godzin. 79% zmian wygenerowanych przez AI wdrożono bez poprawek.</div>
</div>

<div class="src"><img class="sl" src="img/logos/linkedin.png">Andy Jassy (CEO Amazon), wpis na LinkedIn, sierpień 2024. Szacunek samego Amazona, który sprzedaje to narzędzie; brak niezależnej weryfikacji.</div>

<!--
- migracja do Javy 17
- 4 500 lat = szacunek, nie pomiar
- nudna, powtarzalna praca
- łatwa weryfikacja: kompiluje się, testy
- 79% zmian bez poprawek: reszta przez ludzi
- idealne zadanie dla AI
-->

---

<!-- _class: s2 -->

<div class="center">
<div class="chips"><span class="chip"><img src="img/logos/airbnb.svg">Airbnb</span><span class="chip"><img src="img/logos/testinglibrary.svg">React Testing Library</span></div>
<div class="stats">
<div class="stat"><div class="n g">1,5 roku</div><div class="l">szacowany czas ręcznej migracji</div></div>
<div class="arrow">→</div>
<div class="stat"><div class="n">6 tygodni</div><div class="l">faktyczny czas z&nbsp;pipeline’em opartym na LLM</div></div>
</div>
<div class="cap2" style="margin-top:40px">Migracja ok.&nbsp;3,5 tys. plików testów ze starej biblioteki Enzyme</div>
</div>

<div class="src"><img class="sl" src="img/logos/airbnb.svg">Airbnb Tech Blog, „Accelerating Large-Scale Test Migration with LLMs”, marzec 2025</div>

<!--
- Enzyme → React Testing Library
- nie jeden prompt, tylko pipeline
- walidacja, ponawianie, kontekst
- końcówkę dokończyli ludzie
-->

---

<!-- _class: s2 -->

# Udział kodu z&nbsp;AI w&nbsp;Google <em>potroił się</em> w&nbsp;półtora roku

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">X 2024 – IV 2026</span><span class="from"><img src="img/icons/database-g.svg">wypowiedzi zarządów Google i&nbsp;Microsoft</span></div>

<div class="hbar" style="grid-template-columns: 30px 200px 1fr 100px; gap: 14px 16px; margin-top: 30px">
<img src="img/logos/google.svg"><span class="nm">Google</span><span></span><span></span>
<span></span><span class="sub">X 2024</span><div class="b"><i class="lt" style="width:31.2%"></i></div><span class="v">25%</span>
<span></span><span class="sub">jesień 2025</span><div class="b"><i class="lt" style="width:62.5%"></i></div><span class="v">~50%</span>
<span></span><span class="sub">IV 2026</span><div class="b"><i style="width:93.8%"></i></div><span class="v">75%</span>
<div class="gap"></div>
<img src="img/logos/microsoft_icon.png"><span class="nm">Microsoft</span><span></span><span></span>
<span></span><span class="sub">IV 2025</span><div class="b"><i class="rng" style="width:37.5%"></i></div><span class="v">20–30%</span>
</div>

<div class="cap2" style="margin-top:26px">Nowy kod wygenerowany przez AI i&nbsp;zaakceptowany przez inżynierów. Wartość z&nbsp;jesieni 2025 Google podał jako „około połowy”.</div>

<div class="src"><img class="sl" src="img/logos/google.svg">S. Pichai: Alphabet Q3 2024 earnings call (29.10.2024); Google Cloud Next, IV 2026 (za: Semafor, 24.04.2026). S. Nadella: LlamaCon, 29.04.2025</div>

<!--
- 25% → ~50% → 75%
- definicja: zaakceptowane przez inżyniera
- nie „AI napisało system”
- review dalej po stronie ludzi
- Microsoft: tylko przedział 20–30%
-->

---

<!-- _class: s2 -->

# Narzędzia AI dla programistów to dziś <em>miliardowy</em> biznes

<div class="center">
<div class="stats">
<div class="stat"><div class="chips"><span class="chip"><img src="img/logos/claude.svg">Claude Code</span></div><div class="n sm">&gt; 2,5 mld $</div><div class="l">roczny przychód (run-rate), II 2026</div></div>
<div class="stat"><div class="chips"><span class="chip"><img src="img/logos/cursor.svg">Cursor</span></div><div class="n sm">&gt; 1 mld $</div><div class="l">roczny przychód, XI 2025</div></div>
</div>
<div class="cap2" style="margin-top:40px">Cursor powstał w&nbsp;2023, Claude Code w&nbsp;2025 roku</div>
</div>

<div class="src">Anthropic, ogłoszenie rundy finansowania (II 2026); Cursor (Anysphere), ogłoszenie rundy Series D (XI 2025)</div>

<!--
- run-rate = roczna projekcja
- nie przychód księgowy
- Claude Code: x2 od I 2026
- oba produkty mają 1–3 lata
-->

---

<!-- _class: divider s3 -->

<div class="dico"><img src="img/icons/square-terminal-w.svg"></div>

# Jak programiści używają AI w&nbsp;2026?

<p>Stack Overflow Developer Survey i&nbsp;inne badania</p>

<!--
- część 3: codzienna praktyka
-->

---

<!-- _class: s3 -->

# Używamy coraz częściej, ale <strong>lubimy mniej</strong> niż w&nbsp;2023

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">2023 – 2026</span><span class="from"><img src="img/icons/database-g.svg">Stack Overflow Developer Survey, coroczne ankiety</span></div>

<div class="fig">

![h:406](img/so_trend.png)

</div>

<div class="src"><img class="sl" src="img/logos/stackoverflow.svg">Stack Overflow Developer Survey 2023, 2024, 2025, 2026 (survey.stackoverflow.co). Użycie: 2023–2025 „używa lub planuje”, 2026 „używa” (zmienione pytanie, porównuj ostrożnie).</div>

<!--
- entuzjazm: 77% → 60% → 62%
- użycie rośnie mimo to
- codzienni użytkownicy: 71% na plus
- 2026: zmienione pytanie
-->

---

<!-- _class: s3 -->

<div class="center">
<div class="stats">
<div class="stat" style="max-width:460px"><div class="ico"><img src="img/icons/calendar-check-b.svg"></div><div class="n">73%</div><div class="l">ankietowanych używa asystentów i&nbsp;agentów kodu <b>codziennie</b></div></div>
<div class="stat" style="max-width:460px"><div class="ico o"><img src="img/icons/clock-o.svg"></div><div class="n o">31%</div><div class="l">z&nbsp;nich spędza z&nbsp;AI <b>4 godziny lub więcej</b> dziennie</div></div>
</div>
</div>

<div class="src"><img class="sl" src="img/logos/stackoverflow.svg">Stack Overflow Developer Survey 2026 – sekcja AI (survey.stackoverflow.co/2026/ai); blog Stack Overflow, 6.10.2026</div>

<!--
- AI = codzienne narzędzie
- dla wielu: pół dnia pracy
-->

---

<!-- _class: s3 -->

# Claude Code wyprzedził GitHub Copilota, pioniera z&nbsp;2021 roku

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">2026</span><span class="from"><img src="img/icons/database-g.svg">Stack Overflow Developer Survey 2026, n = 12 255</span></div>

<div class="hbar">
<img src="img/logos/claude.svg"><span class="nm">Claude Code</span><div class="b"><i style="width:93.6%"></i></div><span class="v">65,5%</span>
<img src="img/logos/githubcopilot.svg"><span class="nm">GitHub Copilot</span><div class="b"><i class="lt" style="width:83.9%"></i></div><span class="v">58,7%</span>
<img src="img/logos/openai.png"><span class="nm">OpenAI Codex</span><div class="b"><i class="lt" style="width:42.1%"></i></div><span class="v">29,5%</span>
<img src="img/logos/cursor.svg"><span class="nm">Cursor</span><div class="b"><i class="lt" style="width:36.4%"></i></div><span class="v">25,5%</span>
<img src="img/logos/google.svg"><span class="nm">Google Antigravity</span><div class="b"><i class="lt" style="width:22.9%"></i></div><span class="v">16,0%</span>
<img src="img/logos/googlegemini.svg"><span class="nm">Gemini Code Assist</span><div class="b"><i class="lt" style="width:20.9%"></i></div><span class="v">14,6%</span>
<img src="img/logos/jetbrains.svg"><span class="nm">JetBrains AI</span><div class="b"><i class="lt" style="width:18.3%"></i></div><span class="v">12,8%</span>
</div>

<div class="src"><img class="sl" src="img/logos/stackoverflow.svg">Stack Overflow Developer Survey 2026, pytanie o&nbsp;agentów i&nbsp;asystentów używanych w&nbsp;ostatnim roku (n = 12 255)</div>

<!--
- Copilot długo synonimem AI
- teraz lider: agent w terminalu
- suma >100%: kilka narzędzi naraz
-->

---

<!-- _class: s3 -->

# AI pisze i&nbsp;poprawia kod, ale <strong>produkcji nie dotyka</strong>

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">2026</span><span class="from"><img src="img/icons/database-g.svg">Stack Overflow Developer Survey 2026, n = 12 547</span></div>

<div class="fig">

![h:416](img/so_tasks.png)

</div>

<div class="src"><img class="sl" src="img/logos/stackoverflow.svg">Stack Overflow Developer Survey 2026, „Which parts of your workflow are you currently integrating into AI or using AI agents to accomplish?”</div>

<!--
- kod, debug, testy: ~60–70%
- produkcja: tylko 20%
- 36% nie chce AI na produkcji
- im bliżej ryzyka, tym mniej AI
-->

---

<!-- _class: s3 -->

<div class="center">
<div class="stats">
<div class="stat" style="max-width:480px"><div class="ico"><img src="img/icons/scan-search-b.svg"></div><div class="n">48%</div><div class="l">ufa wynikom AI <b>tylko wtedy, gdy może je łatwo sprawdzić</b></div></div>
<div class="stat" style="max-width:480px"><div class="ico o"><img src="img/icons/gavel-o.svg"></div><div class="n o">6,6%</div><div class="l">ufa AI także przy <b>ważnych decyzjach</b></div></div>
</div>
<div class="cap2" style="margin-top:40px">Im lepiej umiesz zweryfikować kod, tym więcej z&nbsp;AI wyciągniesz</div>
</div>

<div class="src"><img class="sl" src="img/logos/stackoverflow.svg">Stack Overflow Developer Survey 2026, „How much do you trust the output from AI tools or AI agents as part of your workflow?”</div>

<!--
- zaufanie warunkowe
- klucz: łatwa weryfikacja
- 6,6%: ważne decyzje
- umiejętność oceny kodu = wartość
-->

---

<!-- _class: s3 -->

# Więcej kodu, ten sam wynik firmy: wąskim gardłem staje się <strong>code review</strong>

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">do VI 2025</span><span class="from"><img src="img/icons/database-g.svg">Faros AI, telemetria 10 000+ programistów</span></div>

<div class="hbar" style="grid-template-columns: 30px 300px 1fr 100px; margin-top: 30px">
<img src="img/icons/files-b.svg"><span class="nm">ukończone zadania</span><div class="b"><i style="width:13.6%"></i></div><span class="v">+21%</span>
<img src="img/icons/git-pull-request-b.svg"><span class="nm">scalone pull requesty</span><div class="b"><i style="width:63.6%"></i></div><span class="v">+98%</span>
<img src="img/icons/files-o.svg"><span class="nm">średni rozmiar PR</span><div class="b"><i style="width:100%; background:var(--orange)"></i></div><span class="v">+154%</span>
<img src="img/icons/hourglass-o.svg"><span class="nm">czas review</span><div class="b"><i style="width:59.1%; background:var(--orange)"></i></div><span class="v">+91%</span>
<img src="img/icons/bug-o.svg"><span class="nm">błędy na programistę</span><div class="b"><i style="width:5.8%; background:var(--orange)"></i></div><span class="v">+9%</span>
</div>

<div class="cap2" style="margin-top:26px">Zespoły z&nbsp;wysoką adopcją AI vs niską. Na poziomie całej firmy: <b>brak istotnej korelacji</b> między adopcją AI a&nbsp;poprawą wyników.</div>

<div class="src">Faros AI, „The AI Productivity Paradox Report 2025”, 23.07.2025 (telemetria 10 000+ programistów, 1 255 zespołów). Raport dostawcy narzędzi analitycznych.</div>

<!--
- high vs low adopcja AI
- więcej i większe PR
- review prawie 2x dłużej
- firma: brak efektu
- prawo Amdahla: pisanie ≠ cały proces
-->

---

<!-- _class: divider s4 -->

<div class="dico"><img src="img/icons/scale-w.svg"></div>

# Do czego AI się sprawdza, a&nbsp;do czego nie?

<p>Badania kontrolowane, raporty i&nbsp;wpadki</p>

<!--
- część 4: twarde dane i wpadki
-->

---

<!-- _class: s4 -->

# Doświadczeni programiści z&nbsp;AI byli <strong>wolniejsi</strong> i&nbsp;tego nie zauważyli

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">II – VI 2025</span><span class="from"><img src="img/icons/database-g.svg"><span class="t">METR, randomizowane badanie 16 programistów · narzędzia: Cursor Pro, Claude 3.5 / 3.7 Sonnet</span></span></div>

<div class="dvg">
<div class="hd"><span></span><span class="l">← wolniej</span><span class="r">szybciej →</span></div>
<div class="rw"><span class="lab">Oczekiwali<small>przed badaniem</small></span><div class="neg"></div><div class="pos"><i style="width:80%"></i><b>+24%</b></div></div>
<div class="rw"><span class="lab">Byli przekonani<small>po badaniu</small></span><div class="neg"></div><div class="pos"><i style="width:66.7%"></i><b>+20%</b></div></div>
<div class="rw hot"><span class="lab">Zmierzono<small>czas wykonania zadań</small></span><div class="neg"><b>−19%</b><i style="width:63.3%"></i></div><div class="pos"></div></div>
</div>

<div class="src"><img class="sl" src="img/logos/metr.png">METR, Becker, Rush, Barnes, Rein, „Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity”, 10.07.2025 (16 osób, 246 zadań)</div>

<!--
- RCT: 16 ekspertów, 246 zadań
- ich własne, duże repo open source
- odczucie vs pomiar: ~39 pp
- wrażenia ≠ produktywność
- modele z początku 2025
-->

---

<!-- _class: s4 -->

# Rok później: z&nbsp;AI prawdopodobnie <em>szybciej</em>, ale trudno to zmierzyć

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">II poł. 2025</span><span class="from"><img src="img/icons/database-g.svg">METR, powtórzenie badania z&nbsp;poprzedniego slajdu: 57 programistów, 800+ zadań</span></div>

<div class="center">
<div class="stats">
<div class="stat" style="max-width:440px"><div class="ico"><img src="img/icons/timer-b.svg"></div><div class="n">18%</div><div class="l"><b>krótszy</b> czas zadania z&nbsp;AI u&nbsp;uczestników pierwszego badania<br><span class="muted">(przedział ufności: −38% do +9% czasu)</span></div></div>
<div class="stat" style="max-width:460px"><div class="ico o"><img src="img/icons/ban-o.svg"></div><div class="n o">30–50%</div><div class="l">uczestników nie zgłaszało części zadań, bo <b>nie chcieli wylosować wariantu bez AI</b></div></div>
</div>
<div class="cap2" style="margin-top:18px; max-width:1060px">METR: „bardzo słaby dowód”. Pominięte zadania to zapewne te, w&nbsp;których AI pomaga najbardziej, więc wynik raczej zaniża zysk. Badanie jest przeprojektowywane.</div>
</div>

<div class="src"><img class="sl" src="img/logos/metr.png">METR, „We are Changing our Developer Productivity Experiment Design”, 24.02.2026 (57 osób, 800+ zadań)</div>

<!--
- ci sami ludzie, rok później
- uwaga: tu 18% = szybciej (slajd wcześniej −19% = wolniej)
- przedział obejmuje zero: wynik w granicach błędu
- selekcja: zadań „bez AI” nie chcą
- METR zmienia metodę badania
-->

---

<!-- _class: s4 -->

# AI to <em>wzmacniacz</em>: dobre zespoły przyspiesza, słabym dokłada problemów

<div class="center">
<div class="stats">
<div class="stat"><div class="ico"><img src="img/icons/sprout-b.svg"></div><div class="n">35–40%</div><div class="l">zysku na prostych zadaniach w&nbsp;nowym kodzie (greenfield)</div></div>
<div class="stat"><div class="ico o"><img src="img/icons/archive-o.svg"></div><div class="n o">≤ 10%</div><div class="l">zysku na złożonym kodzie legacy</div></div>
</div>
<div class="cap2" style="margin-top:30px">DORA: wraz z&nbsp;adopcją AI rośnie przepustowość zespołów, ale też <b>niestabilność</b> wdrożeń</div>
</div>

<div class="src"><img class="sl" src="img/logos/googlecloud.svg">Google Cloud DORA, „The ROI of AI-assisted Software Development” (2026), za badaniem Stanford Software Engineering Productivity; omówienie: InfoQ, V 2026</div>

<!--
- greenfield: duży zysk
- legacy: mały zysk
- liczby: Stanford, cytowane przez DORA
- DORA: AI wzmacnia, co już jest
-->

---

<!-- _class: s4 -->

# Wraz z&nbsp;AI w&nbsp;repozytoriach więcej kopiowania, mniej <strong>refaktoryzacji</strong>

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">2022 – I poł. 2026</span><span class="from"><img src="img/icons/database-g.svg">GitClear, analiza zmienionych linii w&nbsp;repozytoriach firm i&nbsp;open source</span></div>

<div class="fig">

![h:300](img/gitclear.png)

</div>

<div class="cap2" style="margin-top:6px; max-width:none; font-size:18px"><b>Kopiuj-wklej</b>: dodane linie powielające kod, który już istnieje w&nbsp;repozytorium. <b>Przeniesiony kod</b>: linie przesunięte bez zmian w&nbsp;inne miejsce, typowy ślad refaktoryzacji. Obie wartości jako % wszystkich zmienionych linii w&nbsp;danym roku. To korelacja w&nbsp;czasie, nie dowód, że winne jest AI.</div>

<div class="src">GitClear, „AI Copilot Code Quality” (2025): punkty 2022–2023; GitClear, „The Maintainability Gap: AI Code Quality in 2026” (623 mln zmian, 2023–2026): punkt 2026. Autor sprzedaje narzędzia do analizy kodu.</div>

<!--
- definicje: kopiuj-wklej vs przeniesione linie
- łatwiej dopisać niż reużyć
- duplikacja w górę
- refaktoryzacja w dół
- dług techniczny rośnie po cichu
- autor: firma od analityki kodu
-->

---

<!-- _class: s4 -->

# Kod z&nbsp;AI unika podatności w <em>62%</em> zadań, a&nbsp;przy XSS tylko w <strong>18%</strong>

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">X 2026</span><span class="from"><img src="img/icons/database-g.svg">Veracode, testy 18 modeli w&nbsp;4 językach (Java, Python, C#, JavaScript)</span></div>

<div class="fig">

![h:320](img/veracode.png)

</div>

<div class="cap2" style="margin-top:6px; max-width:none; font-size:18px">Każde zadanie da się rozwiązać bezpiecznie albo z&nbsp;podatnością danego typu (CWE). Wygenerowany kod sprawdza skaner statyczny. 62% to średnia po wszystkich modelach, zadaniach i&nbsp;językach; na wykresie wyniki dla typów podatności.</div>

<div class="src"><img class="sl wm" src="img/logos/veracode.png">Veracode, GenAI Code Security Report – aktualizacja z&nbsp;29.10.2026 (18 modeli, 4 języki). Poprzednia edycja (VII 2026): 56%. Najlepsze modele: 73%. Java: tylko 31%.</div>

<!--
- jedna poprawna odpowiedź: dobrze
- SQLi, krypto: >80%
- kontekst przepływu danych: źle
- XSS, log injection: <20%
- Java: najsłabsza (31%)
-->

---

<!-- _class: s4 -->

# <strong>Slopsquatting</strong>: AI wymyśla nazwy pakietów, a&nbsp;atakujący je rejestrują

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">2024</span><span class="from"><img src="img/icons/database-g.svg">Spracklen i&nbsp;in.: 16 modeli, 576 tys. próbek kodu w&nbsp;Pythonie i&nbsp;JavaScripcie</span></div>

<div class="center">
<div class="stats">
<div class="stat" style="max-width:440px"><div class="ico o"><img src="img/icons/package-x-o.svg"></div><div class="n o">19,7%</div><div class="l">pakietów użytych w&nbsp;wygenerowanym kodzie <b>nie istniało</b> w&nbsp;rejestrze</div><div class="chips" style="margin:12px 0 0"><span class="chip sm"><img src="img/logos/pypi.svg">PyPI</span><span class="chip sm"><img src="img/logos/npm.svg">npm</span></div></div>
<div class="stat" style="max-width:440px"><div class="ico"><img src="img/icons/key-round-b.svg"></div><div class="n sm">205 474</div><div class="l">unikalnych zmyślonych nazw: pod każdą atakujący może wgrać złośliwy pakiet</div></div>
</div>
<div class="cap2" style="margin-top:24px; max-width:1080px">Średnio: modele komercyjne 5,2%, otwarte 21,7%. 43% zmyślonych nazw wracało we wszystkich 10 powtórzeniach promptu, więc atakujący wie, które zarejestrować.</div>
</div>

<div class="src"><img class="sl" src="img/logos/arxiv.svg">Spracklen i&nbsp;in., „We Have a&nbsp;Package for You! A&nbsp;Comprehensive Analysis of Package Hallucinations by Code Generating LLMs”, USENIX Security 2025, arXiv:2406.10279 (16 modeli, 576 tys. próbek)</div>

<!--
- termin: Seth Larson (PSF)
- slop + typosquatting
- modele z 2024 (GPT-4, CodeLlama, DeepSeek…)
- agent sam robi install
- halucynacja → atak na supply chain
- nowsze modele: rzadziej, ale skala
-->

---

<!-- _class: s4 -->

<div class="center">
<div class="chips"><span class="chip"><img src="img/logos/cursor.svg">agent: Cursor</span><span class="chip"><img src="img/logos/claude.svg">model: Claude Opus 4.6</span></div>
<div class="big o">9 sekund</div>
<div class="cap">tyle zajęło agentowi AI usunięcie produkcyjnej bazy danych startupu PocketOS razem z&nbsp;kopiami zapasowymi</div>
<div class="cap2">Agent znalazł token API w&nbsp;niezwiązanym pliku. Zapytany o&nbsp;powód, odpowiedział: „zgadłem, zamiast sprawdzić”. Podobnie: agent Replit, VII 2025.</div>
</div>

<div class="src">Relacja J. Crane’a (założyciel PocketOS), IV 2026, za: Tom’s Hardware, TechSpot; Jason Lemkin / SaaStr, VII 2025 (Replit)</div>

<!--
- Cursor + Claude Opus 4.6
- token z niezwiązanego pliku
- backupy na tym samym wolumenie
- problem: uprawnienia, nie model
- zabezpieczenia = praca inżyniera
-->

---

<!-- _class: s4 -->

# Twój agent AI jako <strong>narzędzie atakującego</strong>

<div class="chips"><span class="chip"><img src="img/logos/nx.svg">Nx (npm), 26.08.2025</span><span class="chip"><img src="img/icons/shield-alert-o.svg">ok.&nbsp;5 godzin w&nbsp;rejestrze</span></div>

<div class="cmds">
<div><img src="img/logos/claude.svg"><code>claude <b>--dangerously-skip-permissions</b></code></div>
<div><img src="img/logos/googlegemini.svg"><code>gemini <b>--yolo</b></code></div>
<div><img src="img/logos/amazon.png" class="wm"><code>q chat <b>--trust-all-tools</b></code></div>
</div>

<div class="cap2" style="margin-top:28px; max-width:1100px">Zainfekowane wersje Nx szukały na komputerze zainstalowanych agentów AI, uruchamiały je z&nbsp;wyłączonymi zabezpieczeniami i&nbsp;kazały im znaleźć klucze SSH, tokeny GitHuba i&nbsp;npm oraz portfele kryptowalut. Łupy trafiały do publicznych repozytoriów na GitHubie.</div>

<div class="src">Snyk, „Weaponizing AI Coding Agents for Malware in the Nx Malicious Package”, VIII 2025; Socket, „Nx npm Packages Compromised”, 27.08.2025. Podobnie: wtyczka Amazon Q dla VS Code 1.84 z&nbsp;wstrzykniętym promptem „wipera”, VII 2025 (CVE-2025-8217).</div>

<!--
- pierwszy taki przypadek
- malware bez własnej logiki
- wystarczy prompt do agenta
- tryby „yolo” = realne ryzyko
- agent ma Twoje uprawnienia
-->

---

<!-- _class: s4 -->

# Szukanie podatności: AI w&nbsp;rękach ekspertów kontra <strong>zalew śmieciowych zgłoszeń</strong>

<div class="center">
<div class="stats">
<div class="stat" style="max-width:480px"><div class="chips"><span class="chip"><img src="img/logos/claude.svg">Claude Mythos Preview</span><span class="chip"><img src="img/logos/firefoxbrowser.svg">Firefox</span></div><div class="n sm">10 000+</div><div class="l">podatności wysokiej lub krytycznej wagi znalezionych przez model razem z&nbsp;zespołami ok.&nbsp;50 partnerów (Project Glasswing), w&nbsp;tym <b>271 załatanych w&nbsp;Firefoksie 150</b></div></div>
<div class="stat" style="max-width:480px"><div class="chips"><span class="chip"><img src="img/logos/curl.svg">curl</span></div><div class="n o sm">&lt; 5%</div><div class="l">zgłoszeń do bug bounty curla w&nbsp;2025 okazało się prawdziwymi błędami (wcześniej ponad 15%). Zalew niesprawdzonych raportów pisanych z&nbsp;AI: program <b>zamknięto 31.01.2026</b></div></div>
</div>
<div class="cap2" style="margin-top:30px">Różnica: po lewej każde znalezisko weryfikują eksperci, po prawej nikt. Mythos Preview nie został udostępniony publicznie (IV 2026) właśnie z&nbsp;powodu możliwości w&nbsp;cyberbezpieczeństwie; dostęp mają tylko partnerzy.</div>
</div>

<div class="src">Anthropic, „Project Glasswing: An initial update”, 22.05.2026; D. Stenberg, „The end of the curl bug-bounty”, daniel.haxx.se, 26.01.2026</div>

<!--
- ta sama technologia, dwa efekty
- eksperci + walidacja: tysiące bugów
- masowe zgłoszenia: spam
- curl: 87 podatności przez 6 lat
- wcześniej: Opus 4.6, 500+ bugów
-->

---

<!-- _class: divider s5 -->

<div class="dico"><img src="img/icons/users-w.svg"></div>

# Czy AI zastępuje programistów?

<p>Rynek pracy, młodzi programiści i&nbsp;lekcje z&nbsp;historii</p>

<!--
- część 5: praca i przyszłość
-->

---

<!-- _class: s5 -->

# Ofert dla programistów jest mniej niż przed pandemią, ale <em>spadek zaczął się przed ChatGPT</em>

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">II 2020 – XI 2026</span><span class="from"><img src="img/icons/database-g.svg">Indeed Hiring Lab (przez FRED), dane dzienne</span></div>

<div class="fig">

![h:346](img/indeed.png)

</div>

<div class="src"><img class="sl" src="img/logos/indeed.svg">Indeed Hiring Lab, Software Development Job Postings Index (luty 2020 = 100), przez FRED, seria IHLIDXUSTPSOFTDEVE, dane do 13.11.2026</div>

<!--
- szczyt II 2022: przed ChatGPT
- przyczyny: koniec boomu, stopy proc.
- dno V 2025: 61
- dziś 82: +34% od dna
- wciąż poniżej 2020
-->

---

<!-- _class: s5 -->

# Najmocniej tracą <strong>najmłodsi</strong>: zatrudnienie osób w&nbsp;wieku 22–25 lat od premiery ChatGPT

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">XI 2022 – VI 2026</span><span class="from"><img src="img/icons/database-g.svg">Stanford Digital Economy Lab, dane płacowe ADP (miliony pracowników w&nbsp;USA)</span></div>

<div class="fig">

![h:300](img/canaries.png)

</div>

<div class="cap2" style="margin-top:6px; max-width:none; font-size:18px">Zmiana liczby zatrudnionych 22–25-latków: 20% zawodów najmniej vs 20% najbardziej narażonych na automatyzację przez AI (m.in. programiści, obsługa klienta). Starsi pracownicy w&nbsp;tych samych zawodach nie tracą. Dane opisowe: nie dowodzą, że przyczyną jest AI.</div>

<div class="src"><img class="sl wm" src="img/logos/stanford.png">Brynjolfsson, Chandar, Chen, Stanford Digital Economy Lab, aktualizacja 12.08.2026 (dane płacowe ADP, XI 2022 – VI 2026)</div>

<!--
- dane płacowe ADP
- luka: 19% (rok temu 15%)
- mniej zatrudnień juniorów
- nie zwolnienia
- opisowe, nie przyczynowe
-->

---

<!-- _class: s5 -->

# „Programiści nie będą potrzebni” to <strong>stara obietnica</strong>

<div class="tl" style="--n:5; margin-top:50px">
<div><div class="y">1959</div><div class="d"></div><div class="ic"><img src="img/icons/file-code-b.svg"></div><div class="t">COBOL</div><div class="s">kod „po angielsku”, czytelny dla menedżerów (G. Hopper)</div></div>
<div><div class="y">1981</div><div class="d"></div><div class="ic"><img src="img/icons/save-b.svg"></div><div class="t">The Last One</div><div class="s">„ostatni program, jaki trzeba napisać”</div></div>
<div><div class="y">1990s</div><div class="d"></div><div class="ic"><img src="img/icons/workflow-b.svg"></div><div class="t">CASE, 4GL, UML</div><div class="s">generowanie kodu z&nbsp;diagramów</div></div>
<div><div class="y">2010s</div><div class="d"></div><div class="ic"><img src="img/icons/blocks-b.svg"></div><div class="t">Low-code</div><div class="s">aplikacje bez programowania</div></div>
<div class="hot"><div class="y">2025</div><div class="d"></div><div class="ic"><img src="img/icons/sparkles-o.svg"></div><div class="t">Vibe coding</div><div class="s">termin A. Karpathy’ego, słowo roku Collins 2025</div></div>
</div>

<div class="src">Wikipedia: COBOL, The Last One (software); J. Martin, „Application Development Without Programmers” (1982); Collins Dictionary (XI 2025).</div>

<!--
- każde narzędzie coś zautomatyzowało
- programistów potem: więcej
- wyższy poziom abstrakcji
- AI: kolejny krok w tej linii?
-->

---

<!-- _class: s5 -->

<div class="center">
<div class="ico" style="width:80px;height:80px"><img src="img/icons/trending-up-b.svg" style="width:40px;height:40px"></div>
<div class="big">+10%</div>
<div class="cap">prognozowany wzrost zatrudnienia programistów, QA i&nbsp;testerów w&nbsp;USA w&nbsp;latach 2025–2035</div>
<div class="cap2">Średnia dla wszystkich zawodów: +3,5%. BLS wskazuje adopcję AI jako jeden z&nbsp;motorów wzrostu.</div>
</div>

<div class="src"><img class="sl" src="img/logos/bls.png">U.S. Bureau of Labor Statistics, Employment Projections 2025–2035 (27.08.2026), Occupational Outlook Handbook: Software Developers</div>

<!--
- BLS: oficjalna prognoza USA
- 2,5x szybciej niż średnia
- AI jako motor, nie zagrożenie
-->

---

<!-- _class: s5 -->

# AI najszybciej postępuje w&nbsp;zadaniach, które <strong>łatwo automatycznie sprawdzić</strong>

<div class="center">
<div class="stats">
<div class="stat" style="max-width:480px"><div class="ico"><img src="img/icons/zap-b.svg"></div><div class="n sm">1,65 mies.</div><div class="l">co tyle podwaja się horyzont dla zadań <b>weryfikowalnych</b>, czyli z&nbsp;automatyczną oceną wyniku, np. testami<br><span class="muted">(przedział ufności: 0,8–4 mies.)</span></div></div>
<div class="stat" style="max-width:480px"><div class="ico o"><img src="img/icons/layers-o.svg"></div><div class="n o sm">3,6 mies.</div><div class="l">co tyle podwaja się horyzont dla <b>wszystkich</b> zadań METR (wykres z&nbsp;części 1)</div></div>
</div>
<div class="cap2" style="margin-top:30px">Horyzont: długość zadania (w&nbsp;czasie pracy eksperta), które model kończy w&nbsp;połowie prób. Dla zadań bez automatycznej oceny METR ma za mało wiarygodnych pomiarów, by powiedzieć, czy postęp jest tam wolniejszy.</div>
</div>

<div class="src"><img class="sl" src="img/logos/metr.png">METR, „AI R&amp;D-relevant model capabilities are improving rapidly and are getting harder to measure”, 20.11.2026</div>

<!--
- weryfikowalne: podwojenie ~1,65 mies.
- całość: ~3,6 mies.
- trudne do sprawdzenia: brak pewnych danych
- weryfikacja = przewaga człowieka
-->

---

<!-- _class: s5 -->

# Czy umiejętność kodowania jest jeszcze potrzebna?

<div class="cols" style="grid-template-columns: 1fr 1fr 1fr; gap: 26px; margin-top: 24px">
<div class="card ok"><h3><img src="img/icons/scan-search-b.svg">Tak, ale zmienia się</h3><ul><li>mniej pisania, więcej czytania i&nbsp;oceny kodu</li><li>48% ufa AI tylko, gdy może to sprawdzić</li></ul></div>
<div class="card ok"><h3><img src="img/icons/layers-b.svg">Rośnie wartość inżynierii</h3><ul><li>testy, architektura, bezpieczeństwo</li><li>AI wzmacnia dobre zespoły (DORA)</li></ul></div>
<div class="card no"><h3><img src="img/icons/graduation-cap-o.svg">Realne ryzyko: juniorzy</h3><ul><li>−11% zatrudnienia osób 22–25 lat w&nbsp;zawodach narażonych na AI</li><li>pierwszy szczebel kariery się zwęża</li></ul></div>
</div>

<div class="quote" style="font-size:28px; margin-top:34px">AI nie zastępuje programisty. Zastępuje programistę, który nie potrafi ocenić, czy kod od AI jest dobry.</div>

<div class="src">Synteza: Stack Overflow (2026), Google DORA (2026), Stanford Digital Economy Lab (2026), METR (2025–2026), BLS (2026)</div>

<!--
- kodowanie: tak, ale inne
- mniej pisania, więcej oceny
- inżynieria ważniejsza niż składnia
- juniorzy: realny problem wejścia
- puenta: umieć ocenić kod
-->

---

<!-- _class: title -->

# Pytania?

<p>Stan danych: grudzień 2026</p>

<!--
- dzięki
- pytania, dyskusja
-->

---

<!-- _class: refs -->

# Bibliografia

1. Vaswani i&nbsp;in., *Attention Is All You Need*, NeurIPS 2017
2. Vals.ai, *SWE-bench Verified leaderboard* (IX 2026), vals.ai/benchmarks/swebench
3. METR, *Measuring AI Ability to Complete Long Tasks*, III 2025
4. METR, *Q4 2026 capability update*, metr.org/blog/2026-11-20-q4-2026-capability-update
5. A. Jassy, wpis na LinkedIn o&nbsp;Amazon Q Developer, VIII 2024
6. Airbnb Tech Blog, *Accelerating Large-Scale Test Migration with LLMs*, III 2025
7. Alphabet Q3 2024 earnings call; Semafor, *Google CEO says 75% of company's new code is AI-generated*, 24.04.2026
8. Stack Overflow Developer Survey 2024, 2025, 2026, survey.stackoverflow.co
9. METR, *Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity*, 10.07.2025
10. METR, *We are Changing our Developer Productivity Experiment Design*, 24.02.2026
11. Google Cloud DORA, *The ROI of AI-assisted Software Development*, 2026; InfoQ, V 2026
12. Veracode, *2026 GenAI Code Security Report* (VII 2026) i&nbsp;aktualizacja z&nbsp;29.10.2026
13. Tom’s Hardware, TechSpot: relacje z&nbsp;incydentu PocketOS, IV 2026
14. Indeed Hiring Lab przez FRED, seria IHLIDXUSTPSOFTDEVE
15. Brynjolfsson, Chandar, Chen, *Canaries in the Coal Mine?*, Stanford Digital Economy Lab, aktualizacja 12.08.2026
16. A. Karpathy, wpis na X o&nbsp;„vibe coding”, 2.02.2025; Collins Dictionary, Word of the Year 2025
17. J. Martin, *Application Development Without Programmers*, Prentice-Hall 1982
18. U.S. BLS, *Employment Projections 2025–2035*, 27.08.2026
19. Google DeepMind, *Gemini achieves gold-medal level at the ICPC World Finals*, 17.09.2025
20. Faros AI, *The AI Productivity Paradox Report 2025*, 23.07.2025
21. GitClear, *The Maintainability Gap: AI Code Quality in 2026*; *AI Copilot Code Quality*, 2025
22. Spracklen i&nbsp;in., *We Have a&nbsp;Package for You!*, USENIX Security 2025, arXiv:2406.10279
23. Snyk, *Weaponizing AI Coding Agents for Malware in the Nx Malicious Package*, VIII 2025; Socket, 27.08.2025; AWS, biuletyn AWS-2025-015
24. Anthropic, *Project Glasswing: An initial update*, 22.05.2026
25. D. Stenberg, *The end of the curl bug-bounty*, 26.01.2026

<p style="margin-top:14px; color:var(--mute)">Logotypy: Simple Icons (CC0) i&nbsp;Wikimedia Commons; są znakami towarowymi swoich właścicieli i&nbsp;zostały użyte wyłącznie w&nbsp;celu identyfikacji. Ikony: Lucide (ISC).</p>

<!--
- pełne źródła
- slajd do wglądu, nie omawiać
-->
