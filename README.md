<table width="100%">
  <tr>
    <td width="21%" align="center" valign="middle">
      <img src="https://static.wikia.nocookie.net/maimai/images/d/da/Character_Milk_Maimai_DX_PRiSM_PLUS.png/revision/latest?cb=20250528010042" width="135" alt="Milk from maimai">
    </td>
    <td width="58%" align="center" valign="middle">
      <h1>𝑳𝒆𝒐𝒏𝒓𝒚𝒖𝒖 ♫</h1>
      <p><i>Software engineering student in Germany.<br>I build, break, fix, and write it down.</i></p>
      <p>Hi, I'm Leonryuu. I like turning ideas into small projects that actually run, and untangling complex problems into clear explanations.</p>
      <p>🌙 <b><a href="https://moyo.moe">moyo.moe</a></b> · my day/night watercolor picture-book site: works, logs, a skills star map, and a hidden jazz-bar night</p>
      <p>
        <a href="https://moyo.moe"><img src="https://img.shields.io/badge/website-moyo.moe-ff7eb6?style=flat-square&logo=astro&logoColor=white" alt="Website: moyo.moe"></a>
        <img src="https://img.shields.io/badge/based_in-Bielefeld_🇩🇪-1f6feb?style=flat-square" alt="Based in Bielefeld">
        <img src="https://img.shields.io/badge/public_projects-8-8957e5?style=flat-square" alt="8 public projects">
        <img src="https://img.shields.io/badge/automated_checks-240%2B-2ea043?style=flat-square" alt="240+ automated checks">
      </p>
    </td>
    <td width="21%" align="center" valign="middle">
      <img src="https://static.wikia.nocookie.net/maimai/images/2/29/Character_Salt_Maimai_DX_PRiSM_PLUS.png/revision/latest?cb=20250528010041" width="120" alt="Salt from maimai">
    </td>
  </tr>
</table>

### 👋 About me

- 🎓 Studying software engineering in Germany (HSBI)
- 🌙 Building my own site, [moyo.moe](https://moyo.moe): a hand-drawn, day/night watercolor picture book in Chinese + English, with a small local studio so I can edit the text myself
- 🧩 Into AI agents, data, full-stack products, computer vision and embedded systems
- ☁️ Running my own cloud server with a self-healing, low-token AI assistant that lives in QQ
- 🔌 Wiring AI into the tools I actually use: MCP servers for QQ, my server and WhatsApp
- 🧪 Turning coursework into tested, documented, reproducible demos
- 🎮 Rhythm-game breaks, anime, and making random ideas real

### 🚀 Recent highlights

| When | What |
|:--|:--|
| **Dec&nbsp;22** | 📻 Gave **[moyo.moe](https://moyo.moe)** a **Night Radio**: a mini-player and bilingual `/music/` page with 6 tracks (Opus, loudness-matched to −16 LUFS) that keeps playing across pages once started, a synthesized sound-effect pack loaded only when sound is on, a living sky with dusk / night / deep-night phases and a header dial, and a daily star-slip card draw with rarities and a collection book; eager JS held to a 6.5 KB budget, each feature shipped as its own pull request |
| **Dec&nbsp;15** | 🔁 Gave **[Cloud Server](https://github.com/leonryuu29/cloud-server)** a release pipeline: GitHub Actions CI with **41 offline tests** on every PR, a one-command `install.sh` (test → backup → replace → cron → restart, rollback on failure), and self-updates from `main` that skip broken builds. The bot grew to **26 MCP tools**, adding an anime airing tracker with a wake-only-on-new-episodes doorbell and a weekly NetEase Music listening report |
| **Dec&nbsp;6** | 🍸 Added an **on the rocks** night mood to [moyo.moe](https://moyo.moe) (original art and sound only): red/blue bar lights, a glass whose ice melts in real time, a four-tap 150 BPM entry that starts an original walking-bass loop and unlocks a little bar piano; extras are lazy-loaded to stay inside a 6 KB JS budget, checked on a preview branch before going live. Also built a local content studio (`studio.cmd`) that validates edits and re-subsets the fonts |
| **Dec&nbsp;5** | 🌙 Launched **[moyo.moe](https://moyo.moe)**, my personal site: Astro on Cloudflare Pages with day/night watercolor transitions, Chinese + English pages, RSS/sitemap and Open Graph cards, an owner-only stats dashboard behind Cloudflare Access, Playwright smoke tests and scheduled health checks |
| **Dec&nbsp;1** | 📦 Delivered the **Kartonagen data package** for the IPM team three days early: 18 packaging variants (15 with real catalogue dimensions, 3 synthetic edge cases), 75 customers and 2,600 orders built straight from the team's Excel template, a source/assumption PDF, and the checker ported to JavaScript with parity tests against the Python version (**112 tests** green) |
| **Nov&nbsp;29** | 🌏 Built a **[Simplified Chinese UI localization toolkit for CeVIO AI](https://github.com/leonryuu29/cevio-ai-zh-cn)**: 1,716 translated UI strings, a strict QA validator, resource-assembly build + sandboxed load test (6/6 assemblies), and install/uninstall scripts with SHA-256-checked backups |
| **Nov&nbsp;26** | 📦 Delivered **Datenpaket v1.0** for the IPM team: JSON Schema data contract, example + error packages and a one-command checker `pruefe_json.py`, so teammates can validate their JSON without reading the schema |
| **Nov&nbsp;26** | 💬 Self-hosted **[WhatsApp MCP](https://github.com/lharries/whatsapp-mcp)** on Windows (Go bridge with CGO + Python server) so Claude can read my project group chats; found and fixed a bridge bug where out-of-order history batches overwrote a chat's last-active time, and repaired the affected records |

### 🛠️ A few things I've made

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>☁️ <a href="https://github.com/leonryuu29/cloud-server">Cloud Server</a></h4>
      A 2-vCPU cloud VM turned into a self-healing AI assistant: AstrBot + DeepSeek + a hand-written <b>MCP server (26 tools)</b>, a zero-token watchdog that re-sends missed pushes, an important-mail doorbell, MCP-over-SSH collaboration with Claude / Codex, a 26-check acceptance script and <b>41 offline tests</b> gating every PR in GitHub Actions; the server pulls <code>main</code> itself and rolls back if tests or MCP fail. 10 chapters of docs.
      <br><br>
      <code>Python</code> <code>FastMCP</code> <code>AstrBot</code> <code>systemd</code> <code>cron</code>
    </td>
    <td width="50%" valign="top">
      <h4>📦 <a href="https://github.com/leonryuu29/ipm-datenerhebung">ipm-datenerhebung</a></h4>
      Data side of an LLM-assisted variant-management prototype (team project): JSON Schema data contract, synthetic ERP data, Excel → CSV/JSON converter, the <b>Datenpaket v1.0</b> handover and a Kartonagen data package (18 variants, 2,600 orders) with Python + JavaScript checkers. <b>112 tests</b>, including Playwright tests against the team's prototype.
      <br><br>
      <code>Python</code> <code>JavaScript</code> <code>JSON Schema</code> <code>pytest</code> <code>Playwright</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🎬 <a href="https://github.com/leonryuu29/Anitrack">AniTrack</a></h4>
      Full-stack anime library: bilingual metadata, Berlin-time timetable, activity heatmaps, OpenAPI contracts and 26 automated checks.
      <br><br>
      <code>Next.js</code> <code>NestJS</code> <code>MongoDB</code> <code>OpenAPI</code>
    </td>
    <td width="50%" valign="top">
      <h4>🗄️ <a href="https://github.com/leonryuu29/Big-Data-Praktikum">Big-Data-Praktikum</a></h4>
      Redis + Yelp and Cassandra + MovieLens: query-driven tables, CQL, autocomplete, a 5-stage test chain, CI and <b>77 passing tests</b> across both practicals.
      <br><br>
      <code>Redis</code> <code>Cassandra</code> <code>Docker</code> <code>GitHub Actions</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4>🚗 <a href="https://github.com/leonryuu29/yolov3-traffic-counter">YOLOv3 Traffic Counter</a></h4>
      OpenCV DNN + SORT vehicle pipeline with line-crossing counts, speed estimation, tests, a technical paper and reproducible model setup.
      <br><br>
      <code>OpenCV</code> <code>YOLOv3</code> <code>SORT</code> <code>Python</code>
    </td>
    <td width="50%" valign="top">
      <h4>✨ <a href="https://github.com/leonryuu29/particle-swarm-game">Particle Swarm</a></h4>
      Browser game where force fields steer a 2,145-particle swarm; generated art, bounded effects and a headless Edge smoke test.
      <br><br>
      <code>JavaScript</code> <code>Phaser 3</code> <code>CI</code>
    </td>
  </tr>
</table>

### 🤖 AI usage

<p align="center">
  <img src="assets/ai-usage.svg" width="840" alt="AI token dashboard: Codex, Claude (Code + desktop), Antigravity and my QQ bot, with token totals, cache hit rates and zero-token automation">
</p>

<p align="center"><sub>Real numbers, re-counted every 3 days: Codex from its local thread database · Claude Code from its local logs (deduped) · Antigravity from its own pricing ledger · the bot from AstrBot's stats table. The Claude desktop part is entered by hand.</sub></p>

### 💪 Strengths

| | |
|:--|:--|

<p>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript">
  <img src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white" alt="Go">
  <img src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white" alt="Next.js">
  <img src="https://img.shields.io/badge/NestJS-E0234E?style=flat-square&logo=nestjs&logoColor=white" alt="NestJS">
  <img src="https://img.shields.io/badge/Vue_3-42B883?style=flat-square&logo=vuedotjs&logoColor=white" alt="Vue 3">
  <img src="https://img.shields.io/badge/Spring_Boot-6DB33F?style=flat-square&logo=springboot&logoColor=white" alt="Spring Boot">
  <img src="https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white" alt="MongoDB">
  <img src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white" alt="Redis">
  <img src="https://img.shields.io/badge/Cassandra-1287B1?style=flat-square&logo=apachecassandra&logoColor=white" alt="Cassandra">
  <img src="https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white" alt="OpenCV">
  <img src="https://img.shields.io/badge/JSON_Schema-000000?style=flat-square&logo=json&logoColor=white" alt="JSON Schema">
  <img src="https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white" alt="Playwright">
  <img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" alt="Docker">
  <img src="https://img.shields.io/badge/Ubuntu_Server-E95420?style=flat-square&logo=ubuntu&logoColor=white" alt="Ubuntu Server">
  <img src="https://img.shields.io/badge/systemd_·_cron-333333?style=flat-square&logo=linux&logoColor=white" alt="systemd and cron">
  <img src="https://img.shields.io/badge/STM32-03234B?style=flat-square&logo=stmicroelectronics&logoColor=white" alt="STM32">
  <img src="https://img.shields.io/badge/MCP-8A2BE2?style=flat-square&logo=anthropic&logoColor=white" alt="MCP">
  <img src="https://img.shields.io/badge/Claude-D97757?style=flat-square&logo=claude&logoColor=white" alt="Claude">
  <img src="https://img.shields.io/badge/DeepSeek-4D6BFE?style=flat-square&logo=deepseek&logoColor=white" alt="DeepSeek">
  <img src="https://img.shields.io/badge/Antigravity-14B8A6?style=flat-square&logo=googlegemini&logoColor=white" alt="Antigravity">
</p>

### 🌍 Languages

| | Language | Level |
|:--|:--|:--|
| 🇨🇳 | **中文** | Native |
| 🇩🇪 | **Deutsch** | C1 · studying and exams, and living in German |
| 🇬🇧 | **English** | Study & code |
| 🇯🇵 | **日本語** | ちょっとだけ |

<details>
  <summary><strong>Current focus</strong> 🌱</summary>

  <br>

  <ul>
    <li>🎀 Building a Yuzuki Yukari (結月ゆかり) desktop pet</li>
    <li>☁️ Keeping my cloud assistant light and self-healing; next up: a weekly pandas report on my music taste and a Docker + Jupyter data workspace on the server</li>
    <li>🎧 <a href="https://live-deutsch-studio.vercel.app/">Live Deutsch Studio</a>: my private live German → Chinese translation studio for phone and PC</li>
    <li>📚 Turning completed coursework into clear demos while getting better at AI, data science, full-stack engineering, German and embedded systems, and keeping everything a little fun</li>
  </ul>
</details>

<p align="center">
  <a href="https://tenor.com/view/maimai-maimai%E3%81%A7%E3%82%89%E3%81%A3%E3%81%8F%E3%81%99-festiva-light-salt-raz-gif-26864708">
    <img src="https://media.tenor.com/Tvx7_SBXsTAAAAAM/maimai-maimai%E3%81%A7%E3%82%89%E3%81%A3%E3%81%8F%E3%81%99.gif" width="220" alt="Salt and Raz from maimai">
  </a>
  <br>
  <i>小さな一歩でも、毎日進む。</i><br>
  <sub>One small step at a time. ♡</sub>
</p>

<!-- DAILY_CHECKIN_START -->
<p align="center">
  <sub>Daily check-in · Day 8 · Last updated 2026-12-24 (Europe/Berlin)</sub>
</p>
<!-- DAILY_CHECKIN_END -->

<p align="center">
  <sub>Maimai characters © SEGA · Character art via Maimai Wiki · GIF via Tenor</sub>
</p>
