#!/usr/bin/env python3
"""Generate the terminal-style README SVG for opendrone."""
import html

W = 830
PAD = 42
FONT = "'SF Mono', SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

BG = "#080c08"
TERM = "#0b120c"
BAR = "#101a11"
BORDER = "#1d2b1e"
GREEN = "#56e07a"
GREEN_HI = "#7dffa0"
DIM = "#4a6b4f"
MID = "#3fae5c"

LINE = 26
FS = 15
FS_BIG = 26

body = []
cy = 118

def esc(s):
    return html.escape(s, quote=True)

def tspan(s, fill=GREEN, weight="normal"):
    return f'<tspan fill="{fill}" font-weight="{weight}">{esc(s)}</tspan>'

def emit(x, s_parts, size=FS, dy=LINE):
    global cy
    body.append(f'<text x="{x}" y="{cy}" font-size="{size}">{s_parts}</text>')
    cy += dy

def prompt(cmd):
    global cy
    cy += 10
    emit(PAD, tspan("$ ", DIM) + tspan(cmd, DIM))

def gap(px):
    global cy
    cy += px

emit(PAD, tspan("$ cat opendrone/README", DIM))
gap(10)
body.append(f'<text x="{PAD}" y="{cy}" font-size="{FS_BIG}" font-weight="bold" fill="{GREEN_HI}" letter-spacing="1">OPENDRONE</text>')
cy += 34
emit(PAD, tspan("indoor autonomous drone navigation — voice, 3D vision, spatial AI", MID))
emit(PAD, tspan("no GPS · no mocap rig · just a drone and a laptop", MID))

prompt("./opendrone --features")
gap(6)
emit(PAD, tspan("★ ", MID) + tspan("voice → flight", GREEN_HI, "bold") + tspan(' — "go check the kitchen" becomes a flight plan', GREEN))
emit(PAD, tspan("★ ", MID) + tspan("3D vision", GREEN_HI, "bold") + tspan(" — monocular depth + spatial mapping in real time", GREEN))
emit(PAD, tspan("★ ", MID) + tspan("indoor nav", GREEN_HI, "bold") + tspan(" — obstacle-aware pathing where GPS can't reach", GREEN))

prompt("./opendrone --stack")
gap(6)
STACK = [
    ("control",   "python · djitellopy · pid loops"),
    ("vision",    "opencv · monocular depth estimation"),
    ("voice",     "whisper → intent parsing → action graph"),
    ("spatial",   "occupancy grid + frontier exploration"),
]
for label, vals in STACK:
    body.append(
        f'<text y="{cy}" font-size="{FS}">'
        f'<tspan x="{PAD}" fill="{GREEN_HI}" font-weight="bold">{esc(label)}</tspan>'
        f'<tspan x="{PAD+150}" fill="{GREEN}">{esc(vals)}</tspan></text>'
    )
    cy += LINE - 3

prompt("git log --oneline | tail -1")
gap(6)
emit(PAD, tspan("a1b2c3d ", DIM) + tspan("built in a weekend, flown into exactly one (1) wall", GREEN))

prompt("cd .. && gh profile")
gap(6)
emit(PAD, tspan("→ ", MID) + tspan("github.com/jeojdi1", GREEN_HI, "bold") + tspan(" · more projects on devpost.com/Jeojdi", GREEN))

gap(8)
body.append(f'<text x="{PAD}" y="{cy}" font-size="{FS}" fill="{DIM}">$ </text>')
body.append(
    f'<rect x="{PAD+20}" y="{cy-13}" width="9" height="17" fill="{GREEN}">'
    f'<animate attributeName="opacity" values="1;1;0;0" dur="1.2s" repeatCount="indefinite"/></rect>'
)
cy += 30

H = cy + 24

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{FONT}">
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <rect x="8" y="8" width="{W-16}" height="{H-16}" rx="14" fill="{TERM}" stroke="{BORDER}" stroke-width="1.5"/>
  <rect x="9" y="9" width="{W-18}" height="52" rx="13" fill="{BAR}"/>
  <rect x="9" y="40" width="{W-18}" height="22" fill="{BAR}"/>
  <line x1="9" y1="62" x2="{W-9}" y2="62" stroke="{BORDER}" stroke-width="1.5"/>
  <circle cx="40" cy="35" r="7" fill="#1e3322"/>
  <circle cx="64" cy="35" r="7" fill="#1e3322"/>
  <circle cx="88" cy="35" r="7" fill="#1e3322"/>
  <text x="{W-36}" y="41" font-size="14" fill="{DIM}" text-anchor="end">jeojdi1@opendrone: ~</text>
  {chr(10).join(body)}
</svg>'''

out = "opendrone.svg"
with open(out, "w") as f:
    f.write(svg)
print(f"wrote {out}  ({W}x{H})")
