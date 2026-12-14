---
marp: true
theme: default
paginate: true
size: 16:9
lang: en
title: The programmer in the age of language models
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
  .src::before { content: "SOURCE"; flex: none; font-family: 'JetBrains Mono', monospace; font-size: 9px; font-weight: 700; letter-spacing: .1em; background: transparent; color: var(--ink); border: 1px solid var(--ink); padding: 1px 5px; border-radius: 3px; }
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
  .quote::before { content: "“"; color: var(--blue); }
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

<div class="meta">Large Language Models · December 2026</div>

# The programmer in&nbsp;the age of language models: is <em>coding</em> still a&nbsp;necessary skill?

<p>How developers use LLMs in&nbsp;practice: data, studies, case studies</p>

</div><div class="logos"><span><img src="img/logos/openai.png"></span><span><img src="img/logos/claude.svg"></span><span><img src="img/logos/githubcopilot.svg"></span><span><img src="img/logos/googlegemini.svg"></span><span><img src="img/logos/cursor.svg"></span><span><img src="img/logos/jetbrains.svg"></span><span><img src="img/logos/google.svg"></span><span><img src="img/logos/javascript.svg"></span><span><img src="img/logos/stackoverflow.svg"></span></div></div>

<!--
- approx. 30 min, 5 parts
- bar at the top = progress
- sources in footers, full list at the end
- data: as of Dec 2026
-->

---

<!-- _class: divider s1 -->

<div class="dico"><img src="img/icons/history-w.svg"></div>

# A short history

<p>From autocomplete to agents: the key milestones</p>

<!--
- part 1: how we got to agents
-->

---

<!-- _class: s1 -->

# From the Transformer to agents in&nbsp;9 years

<div class="tl" style="--n:8">
<div><div class="y">2017</div><div class="d"></div><div class="ic"><img src="img/logos/google.svg"></div><div class="t">Transformer</div><div class="s">“Attention Is All You Need”</div></div>
<div><div class="y">2020</div><div class="d"></div><div class="ic"><img src="img/logos/openai.png"></div><div class="t">GPT-3</div><div class="s">175B parameters, few-shot learning</div></div>
<div><div class="y">Jun 2021</div><div class="d"></div><div class="ic"><img src="img/logos/githubcopilot.svg"></div><div class="t">GitHub Copilot</div><div class="s">first mass-market coding assistant (Codex)</div></div>
<div class="hot"><div class="y">Nov 2022</div><div class="d"></div><div class="ic"><img src="img/logos/openai.png"></div><div class="t">ChatGPT</div><div class="s">AI reaches everyone</div></div>
<div><div class="y">Mar 2023</div><div class="d"></div><div class="ic"><img src="img/logos/openai.png"></div><div class="t">GPT-4</div><div class="s">a leap in&nbsp;code quality and&nbsp;reasoning</div></div>
<div><div class="y">2024</div><div class="d"></div><div class="ic"><img src="img/logos/openai.png"><img src="img/logos/claude.svg"></div><div class="t">Reasoning and&nbsp;agents</div><div class="s">o1, Claude 3.5 Sonnet, Devin</div></div>
<div class="hot"><div class="y">2025</div><div class="d"></div><div class="ic"><img src="img/logos/claude.svg"><img src="img/logos/openai.png"></div><div class="t">Agents in&nbsp;the terminal</div><div class="s">Claude Code, Codex CLI, “vibe coding”</div></div>
<div><div class="y">2026</div><div class="d"></div><div class="ic"><img src="img/logos/openai.png"><img src="img/logos/claude.svg"><img src="img/logos/googlegemini.svg"></div><div class="t">Hours-long agents</div><div class="s">GPT-5.5, Claude Opus 5 / 5.5, Gemini 3.5</div></div>
</div>

<div class="src">Vaswani et&nbsp;al. (2017); Brown et&nbsp;al. (2020); GitHub Blog (29 Jun 2021); OpenAI (30 Nov 2022, 14 Mar 2023); Cognition (Mar 2024); Anthropic, OpenAI, Google – release announcements 2025–2026</div>

<!--
- focus: the last 4 years
- 2021: suggesting a single line
- 2025+: the agent does the whole task
- reads the repo, tests, opens a PR
-->

---

<!-- _class: s1 -->

<div class="center" style="align-items:flex-start; text-align:left">
<div class="quote" style="font-size:42px">There's a new kind of coding I&nbsp;call <span style="color:var(--orange)">“vibe coding”</span>, where you fully give in to the vibes […] and&nbsp;forget that the code even exists.</div>
<div class="who">Andrej Karpathy, post on X, 2 February 2025. In&nbsp;November 2025, “vibe coding” became Collins Dictionary’s Word of the Year.</div>
</div>

<div class="src"><img class="sl" src="img/logos/x.svg">A. Karpathy, X (2 Feb 2025); Collins Dictionary, Word of the Year 2025 (Nov 2025)</div>

<!--
- Karpathy: OpenAI co-founder
- himself: “for throwaway weekend projects”
- not for production
- we’ll come back to this in part 4
-->

---

<!-- _class: s1 -->

# AI solves real GitHub issues: from <em>33%</em> to <strong>97%</strong> in&nbsp;two years

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">Aug 2024 – Sep 2026</span><span class="from"><img src="img/icons/database-g.svg">Vals.ai, OpenAI, Anthropic</span></div>

<div class="colchart">
<div class="cc"><div class="area"><div class="bar" style="height:33.2%;background:#E3DCF0"><div class="val">33.2%</div><span><img src="img/logos/openai.png"></span></div></div><div class="nm">GPT-4o</div><div class="dt">Aug 2024</div></div>
<div class="cc"><div class="area"><div class="bar" style="height:49.0%;background:#CFC3E8"><div class="val">49.0%</div><span><img src="img/logos/claude.svg"></span></div></div><div class="nm">Claude 3.5 Sonnet</div><div class="dt">Oct 2024</div></div>
<div class="cc"><div class="area"><div class="bar" style="height:62.3%;background:#B6A5DB"><div class="val">62.3%</div><span><img src="img/logos/claude.svg"></span></div></div><div class="nm">Claude 3.7 Sonnet</div><div class="dt">Feb 2025</div></div>
<div class="cc"><div class="area"><div class="bar" style="height:80.9%;background:#8D74C4"><div class="val">80.9%</div><span><img src="img/logos/claude.svg"></span></div></div><div class="nm">Claude Opus 4.5</div><div class="dt">Nov 2025</div></div>
<div class="cc top"><div class="area"><div class="bar" style="height:97.0%;background:var(--blue)"><div class="val">97.0%</div><span><img src="img/logos/claude.svg"></span></div></div><div class="nm">Claude Opus 5</div><div class="dt">Sep 2026</div></div>
</div>

<div class="src">OpenAI (Aug 2024, SWE-bench Verified); Anthropic – model cards (2024–2025); Vals.ai SWE-bench leaderboard (Sep 2026). On 23 Feb 2026 OpenAI stopped reporting this benchmark (training-data contamination).</div>

<!--
- SWE-bench Verified: 500 tasks
- real issues from Python repos
- success = tests pass
- the benchmark is now saturated
- OpenAI: data leaked into training sets
- successors: SWE-bench Pro, METR
-->

---

<!-- _class: s1 -->

# The length of tasks AI completes with&nbsp;50% success <strong>doubles every ~3.6 months</strong>

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">Mar 2023 – Sep 2026</span><span class="from"><img src="img/icons/database-g.svg">METR, time-horizon measurements, as of Nov 2026</span></div>

<div class="fig">

![h:356](img/metr_horizon.png)

</div>

<div class="src"><img class="sl" src="img/logos/metr.png">METR, “Measuring AI Ability to Complete Long Tasks” (Mar 2025); METR, “Q4 2026 capability update” (20 Nov 2026). New task suite (TH2) since 2026; Claude Opus 5.5: 39&nbsp;h, 95% CI 12–1253&nbsp;h.</div>

<!--
- horizon = how long the task takes an expert
- at 50% model success rate
- Mar 2025: about 1 h
- Nov 2026: about 40 h
- huge confidence interval
- log scale!
-->

---

<!-- _class: s1 -->

# ICPC World Finals 2025: AI <em>beats</em> the&nbsp;best student teams

<div class="center">
<div class="stats">
<div class="stat" style="max-width:460px"><div class="chips"><span class="chip"><img src="img/logos/openai.png">OpenAI</span></div><div class="n">12 / 12</div><div class="l">problems solved. No human team solved all of them</div></div>
<div class="stat" style="max-width:460px"><div class="chips"><span class="chip"><img src="img/logos/googlegemini.svg">Gemini 2.5 Deep Think</span></div><div class="n o">problem C</div><div class="l">solved by Gemini and&nbsp;by <b>none</b> of&nbsp;the university teams</div></div>
</div>
<div class="cap2" style="margin-top:36px">The catch: these are closed problems with&nbsp;unambiguous grading. Working in&nbsp;a&nbsp;years-old repository looks completely different.</div>
</div>

<div class="src"><img class="sl" src="img/logos/google.svg">Google DeepMind, “Gemini achieves gold-medal level at the ICPC World Finals”, 17 Sep 2025; OpenAI, announcement of&nbsp;17 Sep 2025 (Baku)</div>

<!--
- Baku, Sep 2025, 5 hours
- models outside the official ranking
- competitive programming practically “solved”
- but: clear task, clear grading
- repositories are a different game (part 4)
-->

---

<!-- _class: divider s2 -->

<div class="dico"><img src="img/icons/building-2-w.svg"></div>

# AI in&nbsp;industry and&nbsp;business

<p>From first experiments to “75% of new code”</p>

<!--
- part 2: companies and money
-->

---

<!-- _class: s2 -->

<div class="center">
<div class="chips"><span class="chip"><img src="img/logos/amazon.png" class="wm">Q Developer</span><span class="chip"><img src="img/logos/openjdk.svg">Java</span></div>
<div class="big">4,500</div>
<div class="cap">developer-years saved, according to Amazon, by the Q&nbsp;Developer agent when moving internal applications to Java&nbsp;17</div>
<div class="cap2">Over half of Amazon’s production Java systems upgraded in&nbsp;under 6&nbsp;months. A single application: from 50 days of work on average to a few hours. 79% of AI-generated changes shipped without edits.</div>
</div>

<div class="src"><img class="sl" src="img/logos/linkedin.png">Andy Jassy (Amazon CEO), LinkedIn post, August 2024. An estimate by Amazon itself, which sells the tool; not independently verified.</div>

<!--
- migration to Java 17
- 4,500 years = estimate, not a measurement
- boring, repetitive work
- easy to verify: it compiles, tests pass
- 79% of changes without edits: humans did the rest
- the ideal task for AI
-->

---

<!-- _class: s2 -->

<div class="center">
<div class="chips"><span class="chip"><img src="img/logos/airbnb.svg">Airbnb</span><span class="chip"><img src="img/logos/testinglibrary.svg">React Testing Library</span></div>
<div class="stats">
<div class="stat"><div class="n g">1.5 years</div><div class="l">estimated time for a manual migration</div></div>
<div class="arrow">→</div>
<div class="stat"><div class="n">6 weeks</div><div class="l">actual time with&nbsp;an LLM-based pipeline</div></div>
</div>
<div class="cap2" style="margin-top:40px">Migration of about&nbsp;3,500 test files from the old Enzyme library</div>
</div>

<div class="src"><img class="sl" src="img/logos/airbnb.svg">Airbnb Tech Blog, “Accelerating Large-Scale Test Migration with LLMs”, March 2025</div>

<!--
- Enzyme → React Testing Library
- not one prompt, but a pipeline
- validation, retries, context
- humans finished the tail end
-->

---

<!-- _class: s2 -->

# The share of AI-written code at&nbsp;Google <em>tripled</em> in&nbsp;18 months

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">Oct 2024 – Apr 2026</span><span class="from"><img src="img/icons/database-g.svg">statements by Google and&nbsp;Microsoft executives</span></div>

<div class="hbar" style="grid-template-columns: 30px 200px 1fr 100px; gap: 14px 16px; margin-top: 30px">
<img src="img/logos/google.svg"><span class="nm">Google</span><span></span><span></span>
<span></span><span class="sub">Oct 2024</span><div class="b"><i class="lt" style="width:31.2%"></i></div><span class="v">25%</span>
<span></span><span class="sub">fall 2025</span><div class="b"><i class="lt" style="width:62.5%"></i></div><span class="v">~50%</span>
<span></span><span class="sub">Apr 2026</span><div class="b"><i style="width:93.8%"></i></div><span class="v">75%</span>
<div class="gap"></div>
<img src="img/logos/microsoft_icon.png"><span class="nm">Microsoft</span><span></span><span></span>
<span></span><span class="sub">Apr 2025</span><div class="b"><i class="rng" style="width:37.5%"></i></div><span class="v">20–30%</span>
</div>

<div class="cap2" style="margin-top:26px">New code generated by AI and&nbsp;accepted by engineers. Google gave the fall 2025 value as “about half”.</div>

<div class="src"><img class="sl" src="img/logos/google.svg">S. Pichai: Alphabet Q3 2024 earnings call (29 Oct 2024); Google Cloud Next, Apr 2026 (via Semafor, 24 Apr 2026). S. Nadella: LlamaCon, 29 Apr 2025</div>

<!--
- 25% → ~50% → 75%
- definition: accepted by an engineer
- not “AI wrote the system”
- review still done by humans
- Microsoft: only a 20–30% range
-->

---

<!-- _class: s2 -->

# AI developer tools are now a <em>billion-dollar</em> business

<div class="center">
<div class="stats">
<div class="stat"><div class="chips"><span class="chip"><img src="img/logos/claude.svg">Claude Code</span></div><div class="n sm">&gt; $2.5B</div><div class="l">annual revenue (run-rate), Feb 2026</div></div>
<div class="stat"><div class="chips"><span class="chip"><img src="img/logos/cursor.svg">Cursor</span></div><div class="n sm">&gt; $1B</div><div class="l">annual revenue, Nov 2025</div></div>
</div>
<div class="cap2" style="margin-top:40px">Cursor launched in&nbsp;2023, Claude Code in&nbsp;2025</div>
</div>

<div class="src">Anthropic, funding round announcement (Feb 2026); Cursor (Anysphere), Series D announcement (Nov 2025)</div>

<!--
- run-rate = annualized projection
- not booked revenue
- Claude Code: 2x since Jan 2026
- both products are 1–3 years old
-->

---

<!-- _class: divider s3 -->

<div class="dico"><img src="img/icons/square-terminal-w.svg"></div>

# How do developers use AI in&nbsp;2026?

<p>Stack Overflow Developer Survey and&nbsp;other studies</p>

<!--
- part 3: everyday practice
-->

---

<!-- _class: s3 -->

# We use it more and more, but <strong>like it less</strong> than in&nbsp;2023

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">2023 – 2026</span><span class="from"><img src="img/icons/database-g.svg">Stack Overflow Developer Survey, annual</span></div>

<div class="fig">

![h:406](img/so_trend.png)

</div>

<div class="src"><img class="sl" src="img/logos/stackoverflow.svg">Stack Overflow Developer Survey 2023, 2024, 2025, 2026 (survey.stackoverflow.co). Usage: 2023–2025 “using or planning to use”, 2026 “using” (question changed, compare with care).</div>

<!--
- favorability: 77% → 60% → 62%
- usage keeps growing anyway
- daily users: 71% favorable
- 2026: question changed
-->

---

<!-- _class: s3 -->

<div class="center">
<div class="stats">
<div class="stat" style="max-width:460px"><div class="ico"><img src="img/icons/calendar-check-b.svg"></div><div class="n">73%</div><div class="l">of respondents use coding assistants and&nbsp;agents <b>daily</b></div></div>
<div class="stat" style="max-width:460px"><div class="ico o"><img src="img/icons/clock-o.svg"></div><div class="n o">31%</div><div class="l">of&nbsp;them spend <b>4 hours or more</b> a&nbsp;day with&nbsp;AI</div></div>
</div>
</div>

<div class="src"><img class="sl" src="img/logos/stackoverflow.svg">Stack Overflow Developer Survey 2026 – AI section (survey.stackoverflow.co/2026/ai); Stack Overflow blog, 6 Oct 2026</div>

<!--
- AI = an everyday tool
- for many: half the working day
-->

---

<!-- _class: s3 -->

# Claude Code has overtaken GitHub Copilot, the&nbsp;2021 pioneer

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">2026</span><span class="from"><img src="img/icons/database-g.svg">Stack Overflow Developer Survey 2026, n = 12,255</span></div>

<div class="hbar">
<img src="img/logos/claude.svg"><span class="nm">Claude Code</span><div class="b"><i style="width:93.6%"></i></div><span class="v">65.5%</span>
<img src="img/logos/githubcopilot.svg"><span class="nm">GitHub Copilot</span><div class="b"><i class="lt" style="width:83.9%"></i></div><span class="v">58.7%</span>
<img src="img/logos/openai.png"><span class="nm">OpenAI Codex</span><div class="b"><i class="lt" style="width:42.1%"></i></div><span class="v">29.5%</span>
<img src="img/logos/cursor.svg"><span class="nm">Cursor</span><div class="b"><i class="lt" style="width:36.4%"></i></div><span class="v">25.5%</span>
<img src="img/logos/google.svg"><span class="nm">Google Antigravity</span><div class="b"><i class="lt" style="width:22.9%"></i></div><span class="v">16.0%</span>
<img src="img/logos/googlegemini.svg"><span class="nm">Gemini Code Assist</span><div class="b"><i class="lt" style="width:20.9%"></i></div><span class="v">14.6%</span>
<img src="img/logos/jetbrains.svg"><span class="nm">JetBrains AI</span><div class="b"><i class="lt" style="width:18.3%"></i></div><span class="v">12.8%</span>
</div>

<div class="src"><img class="sl" src="img/logos/stackoverflow.svg">Stack Overflow Developer Survey 2026, question on agents and&nbsp;assistants used in&nbsp;the past year (n = 12,255)</div>

<!--
- Copilot long synonymous with AI
- new leader: an agent in the terminal
- sums to >100%: several tools at once
-->

---

<!-- _class: s3 -->

# AI writes and&nbsp;fixes code, but <strong>stays away from production</strong>

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">2026</span><span class="from"><img src="img/icons/database-g.svg">Stack Overflow Developer Survey 2026, n = 12,547</span></div>

<div class="fig">

![h:416](img/so_tasks.png)

</div>

<div class="src"><img class="sl" src="img/logos/stackoverflow.svg">Stack Overflow Developer Survey 2026, “Which parts of your workflow are you currently integrating into AI or using AI agents to accomplish?”</div>

<!--
- code, debugging, tests: ~60–70%
- production: only 20%
- 36% don’t want AI in production
- the closer to risk, the less AI
-->

---

<!-- _class: s3 -->

<div class="center">
<div class="stats">
<div class="stat" style="max-width:480px"><div class="ico"><img src="img/icons/scan-search-b.svg"></div><div class="n">48%</div><div class="l">trust AI output <b>only when they can easily check it</b></div></div>
<div class="stat" style="max-width:480px"><div class="ico o"><img src="img/icons/gavel-o.svg"></div><div class="n o">6.6%</div><div class="l">trust AI even for <b>high-stakes decisions</b></div></div>
</div>
<div class="cap2" style="margin-top:40px">The better you can verify code, the more you get out of&nbsp;AI</div>
</div>

<div class="src"><img class="sl" src="img/logos/stackoverflow.svg">Stack Overflow Developer Survey 2026, “How much do you trust the output from AI tools or AI agents as part of your workflow?”</div>

<!--
- conditional trust
- key: easy verification
- 6.6%: high-stakes decisions
- ability to judge code = value
-->

---

<!-- _class: s3 -->

# More code, same company results: <strong>code review</strong> becomes the bottleneck

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">through Jun 2025</span><span class="from"><img src="img/icons/database-g.svg">Faros AI, telemetry from 10,000+ developers</span></div>

<div class="hbar" style="grid-template-columns: 30px 300px 1fr 100px; margin-top: 30px">
<img src="img/icons/files-b.svg"><span class="nm">tasks completed</span><div class="b"><i style="width:13.6%"></i></div><span class="v">+21%</span>
<img src="img/icons/git-pull-request-b.svg"><span class="nm">pull requests merged</span><div class="b"><i style="width:63.6%"></i></div><span class="v">+98%</span>
<img src="img/icons/files-o.svg"><span class="nm">average PR size</span><div class="b"><i style="width:100%; background:var(--orange)"></i></div><span class="v">+154%</span>
<img src="img/icons/hourglass-o.svg"><span class="nm">review time</span><div class="b"><i style="width:59.1%; background:var(--orange)"></i></div><span class="v">+91%</span>
<img src="img/icons/bug-o.svg"><span class="nm">bugs per developer</span><div class="b"><i style="width:5.8%; background:var(--orange)"></i></div><span class="v">+9%</span>
</div>

<div class="cap2" style="margin-top:26px">High-AI-adoption teams vs low-adoption teams. At the company level: <b>no significant correlation</b> between AI adoption and&nbsp;improved outcomes.</div>

<div class="src">Faros AI, “The AI Productivity Paradox Report 2025”, 23 Jul 2025 (telemetry from 10,000+ developers, 1,255 teams). Report by an analytics-tool vendor.</div>

<!--
- high vs low AI adoption
- more and bigger PRs
- review takes almost 2x longer
- company: no effect
- Amdahl’s law: writing ≠ the whole process
-->

---

<!-- _class: divider s4 -->

<div class="dico"><img src="img/icons/scale-w.svg"></div>

# Where does AI work, and&nbsp;where doesn’t it?

<p>Controlled studies, reports and&nbsp;failures</p>

<!--
- part 4: hard data and failures
-->

---

<!-- _class: s4 -->

# Experienced developers using AI were <strong>slower</strong> and&nbsp;didn’t notice

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">Feb – Jun 2025</span><span class="from"><img src="img/icons/database-g.svg"><span class="t">METR, randomized trial with 16 developers · tools: Cursor Pro, Claude 3.5 / 3.7 Sonnet</span></span></div>

<div class="dvg">
<div class="hd"><span></span><span class="l">← slower</span><span class="r">faster →</span></div>
<div class="rw"><span class="lab">Expected<small>before the study</small></span><div class="neg"></div><div class="pos"><i style="width:80%"></i><b>+24%</b></div></div>
<div class="rw"><span class="lab">Believed<small>after the study</small></span><div class="neg"></div><div class="pos"><i style="width:66.7%"></i><b>+20%</b></div></div>
<div class="rw hot"><span class="lab">Measured<small>task completion time</small></span><div class="neg"><b>−19%</b><i style="width:63.3%"></i></div><div class="pos"></div></div>
</div>

<div class="src"><img class="sl" src="img/logos/metr.png">METR, Becker, Rush, Barnes, Rein, “Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity”, 10 Jul 2025 (16 people, 246 tasks)</div>

<!--
- RCT: 16 experts, 246 tasks
- their own large open-source repos
- perception vs measurement: ~39 pp
- feeling ≠ productivity
- early-2025 models
-->

---

<!-- _class: s4 -->

# A year later: <em>probably faster</em> with&nbsp;AI, but hard to measure

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">H2 2025</span><span class="from"><img src="img/icons/database-g.svg">METR, follow-up to the previous slide’s study: 57 developers, 800+ tasks</span></div>

<div class="center">
<div class="stats">
<div class="stat" style="max-width:440px"><div class="ico"><img src="img/icons/timer-b.svg"></div><div class="n">18%</div><div class="l"><b>shorter</b> task time with&nbsp;AI among participants of&nbsp;the original study<br><span class="muted">(confidence interval: −38% to +9% time)</span></div></div>
<div class="stat" style="max-width:460px"><div class="ico o"><img src="img/icons/ban-o.svg"></div><div class="n o">30–50%</div><div class="l">of participants withheld some tasks because they <b>didn’t want to draw the no-AI condition</b></div></div>
</div>
<div class="cap2" style="margin-top:18px; max-width:1060px">METR: “very weak evidence”. The skipped tasks are likely the ones where AI helps most, so the result probably understates the gain. The study is being redesigned.</div>
</div>

<div class="src"><img class="sl" src="img/logos/metr.png">METR, “We are Changing our Developer Productivity Experiment Design”, 24 Feb 2026 (57 people, 800+ tasks)</div>

<!--
- same people, a year later
- note: here 18% = faster (previous slide −19% = slower)
- interval includes zero: within the margin of error
- selection: nobody wants the “no AI” tasks
- METR is changing its methodology
-->

---

<!-- _class: s4 -->

# AI is an <em>amplifier</em>: it speeds up good teams and&nbsp;adds problems for weak ones

<div class="center">
<div class="stats">
<div class="stat"><div class="ico"><img src="img/icons/sprout-b.svg"></div><div class="n">35–40%</div><div class="l">gain on simple tasks in&nbsp;new code (greenfield)</div></div>
<div class="stat"><div class="ico o"><img src="img/icons/archive-o.svg"></div><div class="n o">≤ 10%</div><div class="l">gain on complex legacy code</div></div>
</div>
<div class="cap2" style="margin-top:30px">DORA: as AI adoption grows, team throughput rises, but so does deployment <b>instability</b></div>
</div>

<div class="src"><img class="sl" src="img/logos/googlecloud.svg">Google Cloud DORA, “The ROI of AI-assisted Software Development” (2026), citing the Stanford Software Engineering Productivity study; coverage: InfoQ, May 2026</div>

<!--
- greenfield: big gain
- legacy: small gain
- numbers: Stanford, cited by DORA
- DORA: AI amplifies what’s already there
-->

---

<!-- _class: s4 -->

# With&nbsp;AI, repositories show more copy-pasting and&nbsp;less <strong>refactoring</strong>

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">2022 – H1 2026</span><span class="from"><img src="img/icons/database-g.svg">GitClear, analysis of changed lines in&nbsp;company and&nbsp;open-source repositories</span></div>

<div class="fig">

![h:300](img/gitclear.png)

</div>

<div class="cap2" style="margin-top:6px; max-width:none; font-size:18px"><b>Copy/paste</b>: added lines that duplicate code already in&nbsp;the repository. <b>Moved code</b>: lines relocated unchanged, a typical sign of refactoring. Both as % of all changed lines in&nbsp;a&nbsp;given year. This is a correlation over time, not proof that AI is to blame.</div>

<div class="src">GitClear, “AI Copilot Code Quality” (2025): 2022–2023 points; GitClear, “The Maintainability Gap: AI Code Quality in 2026” (623M changes, 2023–2026): 2026 point. The author sells code-analysis tools.</div>

<!--
- definitions: copy/paste vs moved lines
- easier to add than to reuse
- duplication up
- refactoring down
- technical debt grows quietly
- author: a code-analytics company
-->

---

<!-- _class: s4 -->

# AI-generated code avoids vulnerabilities in <em>62%</em> of tasks, but only <strong>18%</strong> for XSS

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">Oct 2026</span><span class="from"><img src="img/icons/database-g.svg">Veracode, tests of 18 models in&nbsp;4 languages (Java, Python, C#, JavaScript)</span></div>

<div class="fig">

![h:320](img/veracode.png)

</div>

<div class="cap2" style="margin-top:6px; max-width:none; font-size:18px">Each task can be solved securely or&nbsp;with a vulnerability of a given type (CWE). The generated code is checked by a static scanner. 62% is the average over all models, tasks and&nbsp;languages; the chart shows results by vulnerability type.</div>

<div class="src"><img class="sl wm" src="img/logos/veracode.png">Veracode, GenAI Code Security Report – update of&nbsp;29 Oct 2026 (18 models, 4 languages). Previous edition (Jul 2026): 56%. Best models: 73%. Java: only 31%.</div>

<!--
- one correct answer: good
- SQLi, crypto: >80%
- data-flow context: bad
- XSS, log injection: <20%
- Java: weakest (31%)
-->

---

<!-- _class: s4 -->

# <strong>Slopsquatting</strong>: AI invents package names, and&nbsp;attackers register them

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">2024</span><span class="from"><img src="img/icons/database-g.svg">Spracklen et&nbsp;al.: 16 models, 576K code samples in&nbsp;Python and&nbsp;JavaScript</span></div>

<div class="center">
<div class="stats">
<div class="stat" style="max-width:440px"><div class="ico o"><img src="img/icons/package-x-o.svg"></div><div class="n o">19.7%</div><div class="l">of packages used in&nbsp;generated code <b>did not exist</b> in&nbsp;the registry</div><div class="chips" style="margin:12px 0 0"><span class="chip sm"><img src="img/logos/pypi.svg">PyPI</span><span class="chip sm"><img src="img/logos/npm.svg">npm</span></div></div>
<div class="stat" style="max-width:440px"><div class="ico"><img src="img/icons/key-round-b.svg"></div><div class="n sm">205,474</div><div class="l">unique hallucinated names: an attacker can upload a malicious package under each one</div></div>
</div>
<div class="cap2" style="margin-top:24px; max-width:1080px">On average: commercial models 5.2%, open models 21.7%. 43% of hallucinated names came back in&nbsp;all 10 repetitions of the prompt, so attackers know which ones to register.</div>
</div>

<div class="src"><img class="sl" src="img/logos/arxiv.svg">Spracklen et&nbsp;al., “We Have a&nbsp;Package for You! A&nbsp;Comprehensive Analysis of Package Hallucinations by Code Generating LLMs”, USENIX Security 2025, arXiv:2406.10279 (16 models, 576K samples)</div>

<!--
- term coined by Seth Larson (PSF)
- slop + typosquatting
- 2024 models (GPT-4, CodeLlama, DeepSeek…)
- the agent runs install by itself
- hallucination → supply-chain attack
- newer models: less often, but at scale
-->

---

<!-- _class: s4 -->

<div class="center">
<div class="chips"><span class="chip"><img src="img/logos/cursor.svg">agent: Cursor</span><span class="chip"><img src="img/logos/claude.svg">model: Claude Opus 4.6</span></div>
<div class="big o">9 seconds</div>
<div class="cap">is how long it took an AI agent to delete the startup PocketOS’s production database along with&nbsp;its backups</div>
<div class="cap2">The agent found an API token in&nbsp;an unrelated file. Asked why, it replied: “I guessed instead of verifying”. Similar case: a Replit agent, Jul 2025.</div>
</div>

<div class="src">Account by J. Crane (PocketOS founder), Apr 2026, via Tom’s Hardware, TechSpot; Jason Lemkin / SaaStr, Jul 2025 (Replit)</div>

<!--
- Cursor + Claude Opus 4.6
- token from an unrelated file
- backups on the same volume
- the problem: permissions, not the model
- safeguards = engineering work
-->

---

<!-- _class: s4 -->

# Your AI agent as an <strong>attacker’s tool</strong>

<div class="chips"><span class="chip"><img src="img/logos/nx.svg">Nx (npm), 26 Aug 2025</span><span class="chip"><img src="img/icons/shield-alert-o.svg">about&nbsp;5 hours in&nbsp;the registry</span></div>

<div class="cmds">
<div><img src="img/logos/claude.svg"><code>claude <b>--dangerously-skip-permissions</b></code></div>
<div><img src="img/logos/googlegemini.svg"><code>gemini <b>--yolo</b></code></div>
<div><img src="img/logos/amazon.png" class="wm"><code>q chat <b>--trust-all-tools</b></code></div>
</div>

<div class="cap2" style="margin-top:28px; max-width:1100px">Infected versions of Nx looked for AI agents installed on the machine, ran them with&nbsp;safeguards disabled and&nbsp;told them to find SSH keys, GitHub and&nbsp;npm tokens, and&nbsp;crypto wallets. The loot was pushed to public GitHub repositories.</div>

<div class="src">Snyk, “Weaponizing AI Coding Agents for Malware in the Nx Malicious Package”, Aug 2025; Socket, “Nx npm Packages Compromised”, 27 Aug 2025. Similarly: Amazon Q extension for VS Code 1.84 with&nbsp;an injected “wiper” prompt, Jul 2025 (CVE-2025-8217).</div>

<!--
- first case of its kind
- malware with no logic of its own
- a prompt to the agent is enough
- “yolo” modes = real risk
- the agent has your permissions
-->

---

<!-- _class: s4 -->

# Vulnerability hunting: AI in&nbsp;expert hands vs a <strong>flood of junk reports</strong>

<div class="center">
<div class="stats">
<div class="stat" style="max-width:480px"><div class="chips"><span class="chip"><img src="img/logos/claude.svg">Claude Mythos Preview</span><span class="chip"><img src="img/logos/firefoxbrowser.svg">Firefox</span></div><div class="n sm">10,000+</div><div class="l">high- or critical-severity vulnerabilities found by the model together with&nbsp;teams from about&nbsp;50 partners (Project Glasswing), including <b>271 fixed in&nbsp;Firefox 150</b></div></div>
<div class="stat" style="max-width:480px"><div class="chips"><span class="chip"><img src="img/logos/curl.svg">curl</span></div><div class="n o sm">&lt; 5%</div><div class="l">of curl bug-bounty reports in&nbsp;2025 turned out to be real bugs (previously over 15%). Flooded with unverified AI-written reports, the program was <b>shut down on 31 Jan 2026</b></div></div>
</div>
<div class="cap2" style="margin-top:30px">The difference: on the left, experts verify every finding; on the right, nobody does. Mythos Preview was not released publicly (Apr 2026) precisely because of its cybersecurity capabilities; only partners have access.</div>
</div>

<div class="src">Anthropic, “Project Glasswing: An initial update”, 22 May 2026; D. Stenberg, “The end of the curl bug-bounty”, daniel.haxx.se, 26 Jan 2026</div>

<!--
- same technology, two outcomes
- experts + validation: thousands of bugs
- mass submissions: spam
- curl: 87 vulnerabilities over 6 years
- earlier: Opus 4.6, 500+ bugs
-->

---

<!-- _class: divider s5 -->

<div class="dico"><img src="img/icons/users-w.svg"></div>

# Is AI replacing programmers?

<p>The job market, junior developers and&nbsp;lessons from history</p>

<!--
- part 5: jobs and the future
-->

---

<!-- _class: s5 -->

# There are fewer developer job postings than before the pandemic, but <em>the decline began before ChatGPT</em>

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">Feb 2020 – Nov 2026</span><span class="from"><img src="img/icons/database-g.svg">Indeed Hiring Lab (via FRED), daily data</span></div>

<div class="fig">

![h:346](img/indeed.png)

</div>

<div class="src"><img class="sl" src="img/logos/indeed.svg">Indeed Hiring Lab, Software Development Job Postings Index (Feb 2020 = 100), via FRED, series IHLIDXUSTPSOFTDEVE, data through 13 Nov 2026</div>

<!--
- peak Feb 2022: before ChatGPT
- causes: end of the boom, interest rates
- low May 2025: 61
- today 82: +34% from the low
- still below 2020
-->

---

<!-- _class: s5 -->

# The <strong>youngest</strong> lose the most: employment of 22–25-year-olds since ChatGPT’s launch

<div class="dl"><span class="when"><img src="img/icons/calendar-b.svg">Nov 2022 – Jun 2026</span><span class="from"><img src="img/icons/database-g.svg">Stanford Digital Economy Lab, ADP payroll data (millions of US workers)</span></div>

<div class="fig">

![h:300](img/canaries.png)

</div>

<div class="cap2" style="margin-top:6px; max-width:none; font-size:18px">Change in the number of employed 22–25-year-olds: the 20% of occupations least vs the 20% most exposed to AI automation (incl. software developers, customer service). Older workers in&nbsp;the same occupations are not losing out. Descriptive data: it does not prove that AI is the cause.</div>

<div class="src"><img class="sl wm" src="img/logos/stanford.png">Brynjolfsson, Chandar, Chen, Stanford Digital Economy Lab, update of 12 Aug 2026 (ADP payroll data, Nov 2022 – Jun 2026)</div>

<!--
- ADP payroll data
- gap: 19% (a year ago 15%)
- fewer junior hires
- not layoffs
- descriptive, not causal
-->

---

<!-- _class: s5 -->

# “Programmers won’t be needed” is an <strong>old promise</strong>

<div class="tl" style="--n:5; margin-top:50px">
<div><div class="y">1959</div><div class="d"></div><div class="ic"><img src="img/icons/file-code-b.svg"></div><div class="t">COBOL</div><div class="s">code “in English”, readable by managers (G. Hopper)</div></div>
<div><div class="y">1981</div><div class="d"></div><div class="ic"><img src="img/icons/save-b.svg"></div><div class="t">The Last One</div><div class="s">“the last program you’ll ever need to write”</div></div>
<div><div class="y">1990s</div><div class="d"></div><div class="ic"><img src="img/icons/workflow-b.svg"></div><div class="t">CASE, 4GL, UML</div><div class="s">generating code from&nbsp;diagrams</div></div>
<div><div class="y">2010s</div><div class="d"></div><div class="ic"><img src="img/icons/blocks-b.svg"></div><div class="t">Low-code</div><div class="s">apps without programming</div></div>
<div class="hot"><div class="y">2025</div><div class="d"></div><div class="ic"><img src="img/icons/sparkles-o.svg"></div><div class="t">Vibe coding</div><div class="s">term by A. Karpathy, Collins Word of the Year 2025</div></div>
</div>

<div class="src">Wikipedia: COBOL, The Last One (software); J. Martin, “Application Development Without Programmers” (1982); Collins Dictionary (Nov 2025).</div>

<!--
- each tool automated something
- afterwards: more programmers
- higher level of abstraction
- AI: the next step in this line?
-->

---

<!-- _class: s5 -->

<div class="center">
<div class="ico" style="width:80px;height:80px"><img src="img/icons/trending-up-b.svg" style="width:40px;height:40px"></div>
<div class="big">+10%</div>
<div class="cap">projected employment growth for software developers, QA analysts and&nbsp;testers in&nbsp;the US, 2025–2035</div>
<div class="cap2">Average for all occupations: +3.5%. BLS names AI adoption as one of the drivers of growth.</div>
</div>

<div class="src"><img class="sl" src="img/logos/bls.png">U.S. Bureau of Labor Statistics, Employment Projections 2025–2035 (27 Aug 2026), Occupational Outlook Handbook: Software Developers</div>

<!--
- BLS: official US projection
- 2.5x faster than average
- AI as a driver, not a threat
-->

---

<!-- _class: s5 -->

# AI improves fastest on tasks that are <strong>easy to check automatically</strong>

<div class="center">
<div class="stats">
<div class="stat" style="max-width:480px"><div class="ico"><img src="img/icons/zap-b.svg"></div><div class="n sm">1.65 mo.</div><div class="l">doubling time of the horizon for <b>verifiable</b> tasks, i.e. with&nbsp;automatic grading of the result, e.g. tests<br><span class="muted">(confidence interval: 0.8–4 months)</span></div></div>
<div class="stat" style="max-width:480px"><div class="ico o"><img src="img/icons/layers-o.svg"></div><div class="n o sm">3.6 mo.</div><div class="l">doubling time of the horizon for <b>all</b> METR tasks (chart from part&nbsp;1)</div></div>
</div>
<div class="cap2" style="margin-top:30px">Horizon: the length of a task (in&nbsp;expert working time) that the model completes in&nbsp;half of its attempts. For tasks without automatic grading, METR has too few reliable measurements to say whether progress there is slower.</div>
</div>

<div class="src"><img class="sl" src="img/logos/metr.png">METR, “AI R&amp;D-relevant model capabilities are improving rapidly and are getting harder to measure”, 20 Nov 2026</div>

<!--
- verifiable: doubling ~1.65 mo.
- overall: ~3.6 mo.
- hard to check: no solid data
- verification = the human edge
-->

---

<!-- _class: s5 -->

# Is coding still a necessary skill?

<div class="cols" style="grid-template-columns: 1fr 1fr 1fr; gap: 26px; margin-top: 24px">
<div class="card ok"><h3><img src="img/icons/scan-search-b.svg">Yes, but it’s changing</h3><ul><li>less writing, more reading and&nbsp;reviewing code</li><li>48% trust AI only when they can check it</li></ul></div>
<div class="card ok"><h3><img src="img/icons/layers-b.svg">Engineering matters more</h3><ul><li>testing, architecture, security</li><li>AI amplifies good teams (DORA)</li></ul></div>
<div class="card no"><h3><img src="img/icons/graduation-cap-o.svg">The real risk: juniors</h3><ul><li>−11% employment of 22–25-year-olds in&nbsp;AI-exposed occupations</li><li>the first rung of the career ladder is narrowing</li></ul></div>
</div>

<div class="quote" style="font-size:28px; margin-top:34px">AI doesn’t replace programmers. It replaces programmers who can’t tell whether AI’s code is any good.</div>

<div class="src">Synthesis: Stack Overflow (2026), Google DORA (2026), Stanford Digital Economy Lab (2026), METR (2025–2026), BLS (2026)</div>

<!--
- coding: yes, but different
- less writing, more judging
- engineering matters more than syntax
- juniors: a real entry problem
- punchline: be able to judge code
-->

---

<!-- _class: title -->

# Questions?

<p>Data as of December 2026</p>

<!--
- thanks
- questions, discussion
-->

---

<!-- _class: refs -->

# References

1. Vaswani et&nbsp;al., *Attention Is All You Need*, NeurIPS 2017
2. Vals.ai, *SWE-bench Verified leaderboard* (Sep 2026), vals.ai/benchmarks/swebench
3. METR, *Measuring AI Ability to Complete Long Tasks*, Mar 2025
4. METR, *Q4 2026 capability update*, metr.org/blog/2026-11-20-q4-2026-capability-update
5. A. Jassy, LinkedIn post on&nbsp;Amazon Q Developer, Aug 2024
6. Airbnb Tech Blog, *Accelerating Large-Scale Test Migration with LLMs*, Mar 2025
7. Alphabet Q3 2024 earnings call; Semafor, *Google CEO says 75% of company's new code is AI-generated*, 24 Apr 2026
8. Stack Overflow Developer Survey 2024, 2025, 2026, survey.stackoverflow.co
9. METR, *Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity*, 10 Jul 2025
10. METR, *We are Changing our Developer Productivity Experiment Design*, 24 Feb 2026
11. Google Cloud DORA, *The ROI of AI-assisted Software Development*, 2026; InfoQ, May 2026
12. Veracode, *2026 GenAI Code Security Report* (Jul 2026) and&nbsp;update of 29 Oct 2026
13. Tom’s Hardware, TechSpot: coverage of the PocketOS incident, Apr 2026
14. Indeed Hiring Lab via FRED, series IHLIDXUSTPSOFTDEVE
15. Brynjolfsson, Chandar, Chen, *Canaries in the Coal Mine?*, Stanford Digital Economy Lab, update of 12 Aug 2026
16. A. Karpathy, post on X about&nbsp;“vibe coding”, 2 Feb 2025; Collins Dictionary, Word of the Year 2025
17. J. Martin, *Application Development Without Programmers*, Prentice-Hall 1982
18. U.S. BLS, *Employment Projections 2025–2035*, 27 Aug 2026
19. Google DeepMind, *Gemini achieves gold-medal level at the ICPC World Finals*, 17 Sep 2025
20. Faros AI, *The AI Productivity Paradox Report 2025*, 23 Jul 2025
21. GitClear, *The Maintainability Gap: AI Code Quality in 2026*; *AI Copilot Code Quality*, 2025
22. Spracklen et&nbsp;al., *We Have a&nbsp;Package for You!*, USENIX Security 2025, arXiv:2406.10279
23. Snyk, *Weaponizing AI Coding Agents for Malware in the Nx Malicious Package*, Aug 2025; Socket, 27 Aug 2025; AWS, security bulletin AWS-2025-015
24. Anthropic, *Project Glasswing: An initial update*, 22 May 2026
25. D. Stenberg, *The end of the curl bug-bounty*, 26 Jan 2026

<p style="margin-top:14px; color:var(--mute)">Logos: Simple Icons (CC0) and&nbsp;Wikimedia Commons; they are trademarks of their respective owners and&nbsp;are used for identification only. Icons: Lucide (ISC).</p>

<!--
- full sources
- reference slide, not presented
-->
