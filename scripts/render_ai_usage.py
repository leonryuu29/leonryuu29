#!/usr/bin/env python3
"""Render assets/ai-usage.svg from data/ai-usage.json.

Usage:  python3 scripts/render_ai_usage.py
The JSON is refreshed by collect_usage.ps1 on Moyo's PC; this script only draws.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "data" / "ai-usage.json").read_text(encoding="utf-8"))


def human(n, digits=2):
    n = float(n)
    for unit, div in (("B", 1e9), ("M", 1e6), ("K", 1e3)):
        if n >= div:
            v = n / div
            return f"{v:.{digits}f}{unit}" if v < 100 else f"{v:.0f}{unit}"
    return f"{n:.0f}"


def md(iso):  # 2026-11-27 -> 11/27
    return f"{iso[5:7]}/{iso[8:10]}"


def bigw(s):  # rough rendered width of a .big number (38px, weight 800)
    return sum(10 if ch == "." else 38 if ch in "MBK+" else 23 for ch in s)


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


W, PAD, GAP, CW, CH = 840, 24, 12, 390, 220
ROW_Y = [68, 300, 532]
COL_X = [PAD, PAD + CW + GAP]
H = ROW_Y[-1] + CH + 48


def card(x, y, grad, stroke, icon_title, tag, tag_fill, tag_text, big, unit, sub, bar_label, bar_frac, left, right, stats):
    tw = 8 + len(tag) * 6.6
    bx = x + 20
    parts = [
        f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="14" class="card" stroke="{stroke}"/>',
        f'<rect x="{x}" y="{y}" width="{CW}" height="4" rx="2" fill="url(#{grad})"/>',
        f'<text x="{bx}" y="{y+32}" class="h">{esc(icon_title)}</text>',
        f'<rect x="{x+CW-20-tw}" y="{y+18}" width="{tw:.0f}" height="20" rx="10" fill="{tag_fill}" fill-opacity=".5"/>',
        f'<text x="{x+CW-20-tw/2:.0f}" y="{y+32}" class="tag" fill="{tag_text}" text-anchor="middle">{esc(tag)}</text>',
        f'<text x="{bx}" y="{y+82}" class="big" fill="url(#{grad})">{esc(big)}</text>',
        f'<text x="{bx + bigw(big) + 20}" y="{y+82}" class="u">{esc(unit)}</text>',
        f'<text x="{bx}" y="{y+104}" class="s">{esc(sub)}</text>',
    ]
    if bar_label is not None:
        frac = max(0.02, min(1.0, bar_frac))
        parts += [
            f'<text x="{bx}" y="{y+136}" class="k">{esc(bar_label)}</text>',
            f'<rect x="{bx}" y="{y+144}" width="350" height="10" rx="5" fill="#1f2937"/>',
            f'<rect x="{bx}" y="{y+144}" width="{350*frac:.0f}" height="10" rx="5" fill="url(#{grad})" class="grow"/>',
            f'<text x="{bx}" y="{y+172}" class="k">{esc(left)}</text>',
            f'<text x="{bx+350}" y="{y+172}" class="k" text-anchor="end">{esc(right)}</text>',
        ]
    sx = bx
    for k, v in stats:
        parts.append(f'<text x="{sx}" y="{y+202}" class="k">{esc(k)}</text>')
        sx += 6.3 * len(k) + 6
        parts.append(f'<text x="{sx:.0f}" y="{y+202}" class="v">{esc(v)}</text>')
        sx += 8.2 * len(v) + 22
    return "\n    ".join(parts)


cx, cc, cd, ag, bot = D["codex"], D["claude_code"], D["claude_desktop_manual"], D["antigravity"], D["bot"]
snap = D["collected_at"][:10]
claude_total = cc["tokens"] + cd["tokens"]
grand = cx["tokens"] + claude_total + ag["tokens"] + bot["input"] + bot["output"]

cards = []
b = cx["baseline"]
cards.append(card(COL_X[0], ROW_Y[0], "gX", "#1e3a8a", "⚙️ Codex · " + cx["model"], "daily coding", "#1e3a8a", "#93c5fd",
                  human(cx["tokens"]), "tokens", f'{cx["sessions"]} sessions since {md(cx["since"])} · Codex\'s local thread DB',
                  "growth since " + b["date"], b["tokens"] / cx["tokens"],
                  f'{b["date"]} · {human(b["tokens"])}', f'{md(snap)} · {human(cx["tokens"])}  (+{human(cx["tokens"]-b["tokens"],0)})',
                  [(f'cache hit ({cx["cache_hit_date"]})', f'{cx["cache_hit_pct"]}%'), ("sessions", f'{b["sessions"]} → {cx["sessions"]}')]))
cards.append(card(COL_X[1], ROW_Y[0], "gC", "#5b2f22", "✳️ Claude · Code + Desktop", "coding & ops", "#5b2f22", "#f6b89a",
                  human(claude_total), "tokens", f'Claude Code {human(cc["tokens"])} (live) + desktop {human(cd["tokens"])} (as of {md(cd["as_of"])})',
                  "Claude Code share, from local logs (deduped)", cc["tokens"] / claude_total,
                  f'{human(cc["tokens"])} · {cc["replies"]:,} replies', f'{md(cc["first"])} – {md(cc["last"])}',
                  [("cache read", f'{cc["cache_hit_pct"]:.0f}%'), ("output", human(cc["output"], 1))]))
cards.append(card(COL_X[0], ROW_Y[1], "gA", "#134e4a", "🪐 Antigravity · Gemini 4", "agent IDE", "#134e4a", "#5eead4",
                  human(ag["tokens"]), "tokens", f'{ag["calls"]:,} calls · {ag["conversations"]} chats since {md(ag["first"])} · own ledger',
                  "cache hit", ag["cache_hit_pct"] / 100,
                  f'{human(ag["cache_read"])} of {human(ag["tokens"]-ag["output"])} input from cache', f'{ag["cache_hit_pct"]:.0f}%',
                  [("output", human(ag["output"], 1)), ("top model", ag["top_model"])]))
cards.append(card(COL_X[1], ROW_Y[1], "gB", "#581c87", "🐋 大肥鱼 · QQ bot", "DeepSeek · my VM", "#581c87", "#f0abfc",
                  human(bot["input"]), "input tokens", f'{bot["calls"]} LLM calls since {md(bot["since"])} · AstrBot stats table',
                  "cache hit", bot["cache_hit_pct"] / 100,
                  f'{human(bot["cached"])} of {human(bot["input"])} input from cache', f'{bot["cache_hit_pct"]:.0f}%',
                  [("output", human(bot["output"], 0)), ("avg reply", f'{bot["avg_s"]} s'), ("pushes/day", "11 + mail")]))

# zero-token card (static facts)
x, y = COL_X[0], ROW_Y[2]
zt = [f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="14" class="card" stroke="#14532d"/>',
      f'<rect x="{x}" y="{y}" width="{CW}" height="4" rx="2" fill="url(#gZ)"/>',
      f'<text x="{x+20}" y="{y+32}" class="h">🐕 Zero-token automation</text>',
      f'<text x="{x+20}" y="{y+82}" class="big" fill="url(#gZ)">0</text>',
      f'<text x="{x+58}" y="{y+82}" class="u">tokens per check</text>',
      f'<text x="{x+20}" y="{y+104}" class="s">if code can do it, the model doesn\'t</text>']
for i, line in enumerate(["watchdog · every 10 min · 0.44 s · 33 MB", "mail doorbell · wakes the bot only for real mail",
                          "context capped at 30 turns (was ~20K tokens/call)", "PC agents load only 7 tools · ≈1K tokens"]):
    zt += [f'<circle cx="{x+26}" cy="{y+132+i*24}" r="3.5" fill="#22c55e"/>', f'<text x="{x+38}" y="{y+136+i*24}" class="k">{esc(line)}</text>']
cards.append("\n    ".join(zt))

# total card with a stacked share bar
x, y = COL_X[1], ROW_Y[2]
segs = [("Codex", cx["tokens"], "#4d6bfe"), ("Claude", claude_total, "#d97757"), ("Antigravity", ag["tokens"], "#14b8a6"),
        ("bot", bot["input"] + bot["output"], "#a855f7")]
tt = [f'<rect x="{x}" y="{y}" width="{CW}" height="{CH}" rx="14" class="card" stroke="#3f3f46"/>',
      f'<rect x="{x}" y="{y}" width="{CW}" height="4" rx="2" fill="url(#gT)"/>',
      f'<text x="{x+20}" y="{y+32}" class="h">Σ All tools</text>',
      f'<text x="{x+20}" y="{y+82}" class="big" fill="url(#gT)">{human(grand)}</text>',
      f'<text x="{x+20+bigw(human(grand))+12}" y="{y+82}" class="u">tokens in total</text>',
      f'<text x="{x+20}" y="{y+104}" class="s">across 4 AI tools, mostly served from cache</text>']
def pct(v):
    p = 100 * v / grand
    return "<1%" if p < 1 else f"{p:.0f}%"


sx = x + 20
for name, v, col in segs:
    w = max(3, 350 * v / grand)
    tt.append(f'<rect x="{sx:.1f}" y="{y+124}" width="{w:.1f}" height="12" fill="{col}" class="grow"/>')
    sx += w
for i, (name, v, col) in enumerate(segs):
    lx, ly = x + 20 + (i % 2) * 180, y + 162 + (i // 2) * 26
    tt += [f'<rect x="{lx}" y="{ly-9}" width="10" height="10" rx="2" fill="{col}"/>',
           f'<text x="{lx+16}" y="{ly}" class="k">{esc(name)}</text>',
           f'<text x="{lx+160}" y="{ly}" class="v" text-anchor="end">{human(v, 2)} · {esc(pct(v))}</text>']
cards.append("\n    ".join(tt))

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="AI usage dashboard, snapshot {snap}: Codex {human(cx["tokens"])}, Claude {human(claude_total)}, Antigravity {human(ag["tokens"])}, QQ bot {human(bot["input"])} input tokens; {human(grand)} in total">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b0f17"/><stop offset="1" stop-color="#151a2c"/></linearGradient>
    <radialGradient id="halo" cx="0.85" cy="0" r="0.7"><stop offset="0" stop-color="#7c3aed" stop-opacity=".22"/><stop offset="1" stop-color="#7c3aed" stop-opacity="0"/></radialGradient>
    <linearGradient id="gC" x1="0" x2="1"><stop offset="0" stop-color="#d97757"/><stop offset="1" stop-color="#f6b89a"/></linearGradient>
    <linearGradient id="gX" x1="0" x2="1"><stop offset="0" stop-color="#4d6bfe"/><stop offset="1" stop-color="#22d3ee"/></linearGradient>
    <linearGradient id="gA" x1="0" x2="1"><stop offset="0" stop-color="#14b8a6"/><stop offset="1" stop-color="#a7f3d0"/></linearGradient>
    <linearGradient id="gB" x1="0" x2="1"><stop offset="0" stop-color="#a855f7"/><stop offset="1" stop-color="#f472b6"/></linearGradient>
    <linearGradient id="gZ" x1="0" x2="1"><stop offset="0" stop-color="#22c55e"/><stop offset="1" stop-color="#a3e635"/></linearGradient>
    <linearGradient id="gT" x1="0" x2="1"><stop offset="0" stop-color="#e5e7eb"/><stop offset="1" stop-color="#a1a1aa"/></linearGradient>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <style>
      text {{ font-family: 'Segoe UI', -apple-system, 'PingFang SC', 'Microsoft YaHei', sans-serif; }}
      .t {{ font-size: 21px; font-weight: 700; fill: #e6edf3; }}
      .s {{ font-size: 12px; fill: #8b949e; }}
      .h {{ font-size: 14px; font-weight: 600; fill: #e6edf3; }}
      .tag {{ font-size: 11px; font-weight: 600; }}
      .big {{ font-size: 38px; font-weight: 800; }}
      .u {{ font-size: 12px; fill: #8b949e; }}
      .k {{ font-size: 11.5px; fill: #8b949e; }}
      .v {{ font-size: 13px; font-weight: 700; fill: #e6edf3; }}
      .card {{ fill: #0d1117; fill-opacity: .82; }}
      .pulse {{ animation: pulse 2.2s ease-in-out infinite; }}
      @keyframes pulse {{ 0%,100% {{ opacity: .35 }} 50% {{ opacity: 1 }} }}
      .grow {{ transform-box: fill-box; transform-origin: left; animation: grow 1.4s cubic-bezier(.2,.8,.2,1); }}
      @keyframes grow {{ from {{ transform: scaleX(0) }} to {{ transform: scaleX(1) }} }}
    </style>
  </defs>
  <rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" rx="18" fill="url(#halo)"/>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="17" fill="none" stroke="#30363d"/>
  <circle cx="34" cy="38" r="6" fill="#2ea043" filter="url(#glow)" class="pulse"/>
  <text x="50" y="45" class="t">AI Token Dashboard</text>
  <text x="{W-34}" y="45" class="s" text-anchor="end">measured, not estimated · snapshot {snap}</text>
  <g>
    {chr(10).join(cards)}
  </g>
  <text x="{W//2}" y="{H-16}" class="s" text-anchor="middle">Re-counted {snap} from local logs + server stats · Claude desktop part is Moyo's figure as of {md(cd["as_of"])}</text>
</svg>
'''
(ROOT / "assets" / "ai-usage.svg").write_text(svg, encoding="utf-8")
print(f"wrote assets/ai-usage.svg  total={human(grand)}  claude={human(claude_total)}")
