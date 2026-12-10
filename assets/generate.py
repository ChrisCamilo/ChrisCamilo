"""Generate the synthwave SVG assets for the profile README. Run: python assets/generate.py assets"""
import random
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

BG0, BG1, BG2 = "#0D0221", "#1A0B2E", "#261447"
PINK, MAGENTA, CYAN, YELLOW, ORANGE = "#FF2A6D", "#D300C5", "#05D9E8", "#F9C80E", "#FF6C11"
TEXT = "#F5E9FF"
DISPLAY = "'Arial Black','Arial Bold',Impact,'Helvetica Neue',sans-serif"
MONO = "'Courier New',Consolas,'Lucida Console',monospace"

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def halo(fid, color, std=2.5, opacity=0.7):
    """Colored neon halo behind a shape, keeping the shape itself crisp."""
    return f"""
    <filter id="{fid}" x="-15%" y="-60%" width="130%" height="220%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="{std}" result="b"/>
      <feFlood flood-color="{color}" flood-opacity="{opacity}"/>
      <feComposite in2="b" operator="in" result="g"/>
      <feMerge><feMergeNode in="g"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>"""


LINE_GLOW = """
    <filter id="lglow" x="-5%" y="-50%" width="110%" height="200%">
      <feGaussianBlur stdDeviation="2" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>"""


def stars(rng, n, w, h_max):
    out = []
    for _ in range(n):
        x, y = rng.uniform(10, w - 10), rng.uniform(8, h_max)
        r = rng.choice([0.8, 1, 1.2, 1.6])
        d = rng.uniform(0, 4)
        out.append(f'<circle class="tw" cx="{x:.0f}" cy="{y:.0f}" r="{r}" style="animation-delay:-{d:.1f}s"/>')
    return "\n    ".join(out)


def grid(w, top, bottom, vx, n_vert=26, n_horiz=9, dur=3.2):
    """Perspective grid on a floor from y=top to y=bottom, vanishing at (vx, top)."""
    depth = bottom - top
    verts = [
        f'<line x1="{vx + i * 6:.0f}" y1="{top}" x2="{vx + i * (w / n_vert) * 1.6:.0f}" y2="{bottom}"/>'
        for i in range(-n_vert, n_vert + 1)
    ]
    horiz = [
        f'<line class="hl" x1="0" y1="{top}" x2="{w}" y2="{top}" style="animation-delay:-{dur * i / n_horiz:.2f}s"/>'
        for i in range(n_horiz)
    ]
    css = (
        f".hl{{animation:move {dur}s cubic-bezier(.55,0,1,.45) infinite}}"
        f"@keyframes move{{from{{transform:translateY(0);opacity:.15}}"
        f"to{{transform:translateY({depth}px);opacity:1}}}}"
    )
    return "\n      ".join(verts), "\n      ".join(horiz), css


# --- 80s wedge supercar (generic, angular side view, facing right) ---------------------
# Local coordinates: ~298 x 64, ground at y=80. No logos, no specific model.
CAR_W, CAR_GROUND = 298, 80
FRONT_WHEEL, REAR_WHEEL = 240, 62

CAR_BODY = (
    "M12,64 L6,56 L8,38 L70,33 L112,20 L160,18.5 L204,36 L288,47 L297,53 L294,60 "
    "L261,62 A21,21 0 0 0 219,62 L86,62 A24,24 0 0 0 38,62 L12,64 Z"
)
CAR_LOWER = (
    "M9,52 L295,56 L294,60 L261,62 A21,21 0 0 0 219,62 L86,62 A24,24 0 0 0 38,62 L12,64 L6,56 Z"
)
CAR_SIDE_GLASS = "M117,22.5 L157,21.3 L194,35.2 L107,36.2 Z"
CAR_WINDSHIELD = "M160,18.5 L165,18.7 L208,36.4 L203,36.3 Z"
CAR_SHOULDER = "M8,39 L70,34 L112,21 L160,19.5 L204,37 L288,48"
CAR_INTAKE = "M94,44.5 L178,47 L174,57.5 L92,57.5 Z"


def mix(hex_a, hex_b, t):
    a = [int(hex_a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(hex_b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))


def car(color, dark, rim, x, y, s, lights):
    strakes = "".join(
        f'<path d="M{95 + i * 0.5:.1f},{46.4 + i * 2.6:.1f} L{177 - i * 1.0:.1f},{48.6 + i * 2.3:.1f} '
        f'L{177 - i * 1.0:.1f},{50.0 + i * 2.3:.1f} L{95 + i * 0.5:.1f},{47.8 + i * 2.6:.1f} Z"/>'
        for i in range(4)
    )
    louvers = "".join(
        f'<path d="M{84 + i * 6},{36.5 - i * 1.9:.1f} L{90 + i * 6},{29 - i * 1.9:.1f}"/>' for i in range(4)
    )
    bolts = "".join(f'<circle r="1" cx="0" cy="-4.2" transform="rotate({a})"/>' for a in range(0, 360, 72))

    def wheel(cx, cy, r):
        return (
            f'<g transform="translate({cx},{cy})">'
            f'<circle r="{r}" fill="#07030F"/>'
            f'<circle r="{r - 1.2}" fill="none" stroke="#2A1F3D" stroke-width="2.2"/>'
            f'<circle r="{r * 0.6:.1f}" fill="url(#rimFill)"/>'
            f'<circle r="{r * 0.6:.1f}" fill="none" stroke="{rim}" stroke-width="1.3"/>'
            f'<circle r="{r * 0.42:.1f}" fill="#1A1028"/>'
            f'<g class="spin"><g fill="{rim}" opacity=".9">{bolts}</g>'
            f'<circle r="{r * 0.52:.1f}" fill="none" stroke="#FFFFFF" stroke-opacity=".3" stroke-width=".8" stroke-dasharray="5 9"/></g>'
            f'<circle r="1.8" fill="{rim}"/>'
            f"</g>"
        )

    if lights:
        front = (
            '<polygon points="276,33 430,10 430,62 276,41" fill="url(#beam)"/>'
            f'<path d="M255,44 L257,32 L276,33.5 L275,45.4 Z" fill="url(#paint)" stroke="{dark}" stroke-width=".8"/>'
            '<rect x="272.4" y="34" width="3" height="7.5" rx=".6" fill="#FFF6C8"/>'
        )
    else:
        front = f'<path d="M255,44.2 L276,46.8" stroke="{dark}" stroke-width="1.2"/>'

    return f"""<g transform="translate({x:.1f},{y:.1f}) scale({s})">
      <g class="spd" stroke="{rim}" stroke-width="2" stroke-linecap="round" opacity=".55">
        <line x1="-100" y1="38" x2="-10" y2="38"/><line x1="-140" y1="50" x2="-20" y2="50"/><line x1="-80" y1="60" x2="-6" y2="60"/>
      </g>
      <ellipse cx="152" cy="79" rx="152" ry="5" fill="{rim}" opacity=".45" filter="url(#soft)"/>
      <ellipse cx="152" cy="78" rx="130" ry="3" fill="#000" opacity=".75" filter="url(#soft)"/>
      <g stroke="{dark}" stroke-width="2.2" stroke-linecap="round"><path d="M22,26 L25,36"/><path d="M38,26 L41,35"/></g>
      {front}
      <path d="{CAR_BODY}" fill="url(#paint)" stroke="{rim}" stroke-width="1.1" stroke-linejoin="round"/>
      <path d="{CAR_LOWER}" fill="{dark}" opacity=".5"/>
      <path d="M35,62 A27,24 0 0 1 89,62" fill="none" stroke="{dark}" stroke-width="2.4"/>
      <path d="M36,62 A26,23 0 0 1 88,62" fill="none" stroke="#FFFFFF" stroke-opacity=".25" stroke-width=".8"/>
      <path d="M216,62 A24,19.5 0 0 1 264,62" fill="none" stroke="{dark}" stroke-width="1.8"/>
      <path d="{CAR_INTAKE}" fill="#0A0414"/>
      <g fill="url(#paint)" stroke="{dark}" stroke-width=".4">{strakes}</g>
      <path d="M86,59.5 L219,60.5" stroke="{rim}" stroke-width="2.2" stroke-linecap="round"/>
      <path d="{CAR_SIDE_GLASS}" fill="url(#glass)" stroke="#0A0414" stroke-width="1.3"/>
      <path d="M146,21.6 L140,36" stroke="#0A0414" stroke-width="3.2"/>
      <path d="M160,22 L172,22 L156,34.6 L147,34.8 Z" fill="#FFFFFF" opacity=".18"/>
      <path d="{CAR_WINDSHIELD}" fill="{CYAN}" opacity=".7"/>
      <g stroke="#0A0414" stroke-width="2" stroke-linecap="round">{louvers}</g>
      <path d="M190,32.5 L198,28.5 L204,29.6 L201,34 Z" fill="url(#paint)" stroke="{dark}" stroke-width=".8"/>
      <path d="M184,38 L179,60" stroke="{dark}" stroke-width=".9" opacity=".8"/>
      <path d="M112,41 L250,50" stroke="{dark}" stroke-width=".9" opacity=".6"/>
      <path d="{CAR_SHOULDER}" fill="none" stroke="#FFFFFF" stroke-opacity=".55" stroke-width="1"/>
      <path d="M10,41.5 L70,37 L112,24.5" fill="none" stroke="{rim}" stroke-width="1.4" stroke-opacity=".9"/>
      <path d="M2,22 L52,24.5 L52,27.5 L3,25.5 Z" fill="url(#paint)" stroke="{rim}" stroke-width=".9"/>
      <path d="M2,16.5 L7,16.5 L9,29 L4,29 Z" fill="{dark}" stroke="{rim}" stroke-width=".7"/>
      <g filter="url(#tail)">
        <rect x="6.8" y="41" width="5" height="2.4" fill="#FF1744"/>
        <rect x="6.6" y="45" width="5" height="2.4" fill="#FF1744"/>
        <rect x="6.4" y="49" width="5" height="2.4" fill="#FF1744"/>
      </g>
      <path d="M266,59 L296,57.5 L298,60.5 L266,62.4 Z" fill="#0A0414"/>
      <rect x="287" y="51" width="6" height="2.6" rx=".6" fill="{ORANGE}"/>
      {wheel(REAR_WHEEL, 60, 20)}{wheel(FRONT_WHEEL, 62, 18)}
    </g>"""


def car_defs(color, dark):
    light = mix(color, "#FFFFFF", 0.35)
    return f"""
    <linearGradient id="paint" gradientUnits="userSpaceOnUse" x1="0" y1="14" x2="0" y2="64">
      <stop offset="0" stop-color="{light}"/>
      <stop offset=".35" stop-color="{color}"/>
      <stop offset=".75" stop-color="{color}"/>
      <stop offset="1" stop-color="{dark}"/>
    </linearGradient>
    <linearGradient id="glass" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{CYAN}" stop-opacity=".95"/>
      <stop offset=".55" stop-color="#5B2A9E"/>
      <stop offset="1" stop-color="#1A0B2E"/>
    </linearGradient>
    <radialGradient id="rimFill">
      <stop offset="0" stop-color="#C9C2D9"/>
      <stop offset=".7" stop-color="#8A7FA3"/>
      <stop offset="1" stop-color="#4A3F63"/>
    </radialGradient>
    <linearGradient id="beam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#FFF6C8" stop-opacity=".5"/>
      <stop offset="1" stop-color="#FFF6C8" stop-opacity="0"/>
    </linearGradient>
    <filter id="soft" x="-20%" y="-300%" width="140%" height="700%"><feGaussianBlur stdDeviation="3"/></filter>
    <filter id="tail" x="-150%" y="-100%" width="400%" height="300%">
      <feGaussianBlur stdDeviation="1.6" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>"""


CAR_CSS = (
    ".spin{animation:spin .5s linear infinite;transform-box:fill-box;transform-origin:center}"
    "@keyframes spin{to{transform:rotate(360deg)}}"
    ".spd line{stroke-dasharray:28 46;animation:dash .5s linear infinite}"
    "@keyframes dash{to{stroke-dashoffset:74}}"
)


def header():
    W, H, HZ = 1200, 440, 300
    rng = random.Random(7)
    v, h, gcss = grid(W, HZ, H, W / 2)
    stripes, y, gap = [], 238, 3
    while y < HZ:
        stripes.append(f'<rect x="0" y="{y}" width="{W}" height="{gap:.1f}" fill="black"/>')
        y += gap + 9
        gap += 1.6
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Christian Camilo, QA Automation Engineer and SDET">
  <title>Christian Camilo · QA Automation Engineer | SDET</title>
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{BG0}"/>
      <stop offset=".55" stop-color="{BG2}"/>
      <stop offset=".85" stop-color="#6A0F6E"/>
      <stop offset="1" stop-color="{PINK}"/>
    </linearGradient>
    <linearGradient id="sun" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{YELLOW}"/>
      <stop offset=".5" stop-color="{ORANGE}"/>
      <stop offset="1" stop-color="{PINK}"/>
    </linearGradient>
    <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#2A0A3D"/>
      <stop offset="1" stop-color="{BG0}"/>
    </linearGradient>
    <linearGradient id="chrome" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#FFFFFF"/>
      <stop offset=".45" stop-color="{CYAN}"/>
      <stop offset=".5" stop-color="#3A1C71"/>
      <stop offset=".62" stop-color="{MAGENTA}"/>
      <stop offset="1" stop-color="{YELLOW}"/>
    </linearGradient>
    <mask id="sunMask">
      <rect width="{W}" height="{HZ}" fill="white"/>
      {''.join(stripes)}
    </mask>
    <clipPath id="above"><rect width="{W}" height="{HZ}"/></clipPath>
    <clipPath id="below"><rect y="{HZ}" width="{W}" height="{H - HZ}"/></clipPath>
    {halo("titleGlow", PINK, 4, 0.65)}{halo("subGlow", CYAN, 2, 0.6)}{LINE_GLOW}
    <filter id="sunGlow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>
    <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="white" stop-opacity=".2"/>
      <stop offset=".35" stop-color="white" stop-opacity="1"/>
    </linearGradient>
    <mask id="gridFade"><rect y="{HZ}" width="{W}" height="{H - HZ}" fill="url(#fade)"/></mask>
  </defs>
  <style>
    .tw{{fill:{TEXT};animation:tw 4s ease-in-out infinite}}
    @keyframes tw{{0%,100%{{opacity:.15}}50%{{opacity:.9}}}}
    .sun{{animation:pulse 6s ease-in-out infinite}}
    @keyframes pulse{{0%,100%{{opacity:.55}}50%{{opacity:.85}}}}
    {gcss}
    {REDUCED}
  </style>
  <rect width="{W}" height="{H}" fill="url(#sky)"/>
  <g>
    {stars(rng, 60, W, 230)}
  </g>
  <g clip-path="url(#above)">
    <circle class="sun" cx="600" cy="{HZ}" r="150" fill="{PINK}" filter="url(#sunGlow)"/>
    <circle cx="600" cy="{HZ}" r="118" fill="url(#sun)" mask="url(#sunMask)"/>
  </g>
  <polygon points="0,300 90,250 170,272 260,215 340,262 420,236 470,300" fill="#2B0F4C" stroke="{CYAN}" stroke-opacity=".35" stroke-width="1.5"/>
  <polygon points="730,300 790,240 860,268 950,205 1030,256 1110,226 1200,262 1200,300" fill="#2B0F4C" stroke="{CYAN}" stroke-opacity=".35" stroke-width="1.5"/>
  <polygon points="0,300 60,276 130,290 200,262 290,300" fill="{BG1}" stroke="{MAGENTA}" stroke-opacity=".5" stroke-width="1.5"/>
  <polygon points="900,300 980,268 1050,288 1130,258 1200,280 1200,300" fill="{BG1}" stroke="{MAGENTA}" stroke-opacity=".5" stroke-width="1.5"/>
  <rect y="{HZ}" width="{W}" height="{H - HZ}" fill="url(#floor)"/>
  <g clip-path="url(#below)" mask="url(#gridFade)" stroke="{MAGENTA}" stroke-width="1.6" fill="none" filter="url(#lglow)">
    <g opacity=".75">
      {v}
    </g>
    <g stroke="{CYAN}">
      {h}
    </g>
  </g>
  <line x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" stroke="{PINK}" stroke-width="3" filter="url(#lglow)"/>
  <g font-family="{DISPLAY}" font-style="italic" text-anchor="middle">
    <text x="605" y="127" font-size="78" textLength="900" lengthAdjust="spacingAndGlyphs" fill="{BG0}" opacity=".8">CHRISTIAN CAMILO</text>
    <text x="600" y="122" font-size="78" textLength="900" lengthAdjust="spacingAndGlyphs" fill="url(#chrome)" stroke="#2B0F4C" stroke-width="1" filter="url(#titleGlow)">CHRISTIAN CAMILO</text>
  </g>
  <text x="600" y="168" text-anchor="middle" font-family="{MONO}" font-weight="bold" font-size="24" letter-spacing="6" fill="{CYAN}" filter="url(#subGlow)">QA AUTOMATION ENGINEER · SDET</text>
</svg>
"""
    (OUT / "header.svg").write_text(svg, encoding="utf-8")


def section(slug, num, title, color, dark, rim, lights):
    W, H, HZ = 1000, 112, 76
    v, h, gcss = grid(W, HZ, H, 840, n_vert=18, n_horiz=4, dur=2.6)
    s = 0.95
    car_svg = car(color, dark, rim, W - 14 - CAR_W * s, H - 3 - CAR_GROUND * s, s, lights)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{num} {title}">
  <title>{num} · {title}</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{BG0}"/>
      <stop offset=".6" stop-color="{BG1}"/>
      <stop offset="1" stop-color="#3B0F4F"/>
    </linearGradient>
    <linearGradient id="bar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{PINK}"/>
      <stop offset=".5" stop-color="{MAGENTA}"/>
      <stop offset="1" stop-color="{CYAN}"/>
    </linearGradient>
    <clipPath id="card"><rect width="{W}" height="{H}" rx="12"/></clipPath>
    {halo("titleGlow", PINK, 2.5, 0.75)}{halo("numGlow", CYAN, 2.5, 0.7)}{car_defs(color, dark)}
  </defs>
  <style>
    {gcss}
    {CAR_CSS}
    .flick{{animation:flick 7s steps(1) infinite}}
    @keyframes flick{{0%,100%{{opacity:1}}91%{{opacity:.4}}92%{{opacity:1}}94%{{opacity:.6}}95%{{opacity:1}}}}
    {REDUCED}
  </style>
  <g clip-path="url(#card)">
    <rect width="{W}" height="{H}" fill="url(#bg)"/>
    <rect y="{HZ}" width="{W}" height="{H - HZ}" fill="{BG1}"/>
    <g stroke="{MAGENTA}" stroke-width="1" fill="none" opacity=".55">
      {v}
      <g stroke="{CYAN}">{h}</g>
    </g>
    <rect y="{HZ - 2}" width="{W}" height="2" fill="url(#bar)"/>
    {car_svg}
  </g>
  <text x="28" y="60" font-family="{DISPLAY}" font-style="italic" font-size="40" fill="{CYAN}" filter="url(#numGlow)">{num}</text>
  <rect x="100" y="26" width="3" height="38" rx="1.5" fill="{PINK}" opacity=".85"/>
  <text class="flick" x="120" y="58" font-family="{DISPLAY}" font-style="italic" font-size="31" letter-spacing="2" fill="{TEXT}" filter="url(#titleGlow)">{title}</text>
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="12" fill="none" stroke="url(#bar)" stroke-width="2"/>
</svg>
"""
    (OUT / f"section-{slug}.svg").write_text(svg, encoding="utf-8")


def footer():
    W, H, HZ = 1200, 200, 70
    v, h, gcss = grid(W, HZ, H, W / 2, n_horiz=7)
    rng = random.Random(3)
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Thanks for stopping by. Press start to connect on LinkedIn.">
  <title>Thanks for stopping by · Press start to connect</title>
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{BG0}"/>
      <stop offset="1" stop-color="#4A0E5C"/>
    </linearGradient>
    <linearGradient id="floor" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#2A0A3D"/>
      <stop offset="1" stop-color="{BG0}"/>
    </linearGradient>
    <clipPath id="below"><rect y="{HZ}" width="{W}" height="{H - HZ}"/></clipPath>
    {halo("titleGlow", PINK, 2.5, 0.75)}{halo("startGlow", ORANGE, 2, 0.6)}{halo("boxGlow", CYAN, 3, 0.6)}{LINE_GLOW}
  </defs>
  <style>
    .tw{{fill:{TEXT};animation:tw 4s ease-in-out infinite}}
    @keyframes tw{{0%,100%{{opacity:.15}}50%{{opacity:.9}}}}
    .blink{{animation:blink 1.2s steps(1) infinite}}
    @keyframes blink{{0%,100%{{opacity:1}}50%{{opacity:.3}}}}
    {gcss}
    {REDUCED}
  </style>
  <rect width="{W}" height="{HZ}" fill="url(#sky)"/>
  <g>{stars(rng, 25, W, 60)}</g>
  <rect y="{HZ}" width="{W}" height="{H - HZ}" fill="url(#floor)"/>
  <g clip-path="url(#below)" stroke="{MAGENTA}" stroke-width="1.4" fill="none" opacity=".8">
    {v}
    <g stroke="{CYAN}">{h}</g>
  </g>
  <line x1="0" y1="{HZ}" x2="{W}" y2="{HZ}" stroke="{PINK}" stroke-width="3" filter="url(#lglow)"/>
  <text x="600" y="48" text-anchor="middle" font-family="{DISPLAY}" font-style="italic" font-size="30" letter-spacing="3" fill="{TEXT}" filter="url(#titleGlow)">THANKS FOR STOPPING BY</text>
  <rect x="330" y="112" width="540" height="56" rx="8" fill="{BG0}" stroke="{CYAN}" stroke-width="2" filter="url(#boxGlow)"/>
  <text class="blink" x="600" y="148" text-anchor="middle" font-family="{MONO}" font-weight="bold" font-size="22" letter-spacing="3" fill="{YELLOW}" filter="url(#startGlow)">▶ PRESS START TO CONNECT</text>
</svg>
"""
    (OUT / "footer.svg").write_text(svg, encoding="utf-8")


header()
footer()
# slug, number, title, paint, shadow, neon trim, pop-up headlights up?
for args in [
    ("building", "01", "NOW BUILDING", "#E8112D", "#5A0613", PINK, True),
    ("principles", "02", "HOW I THINK ABOUT TESTING", "#1B1B2F", "#05050C", CYAN, False),
    ("stories", "03", "STORIES FROM THE FIELD", "#F9C80E", "#7A5200", ORANGE, True),
    ("ai", "04", "HOW I WORK WITH AI", "#F5F0FF", "#6B5B8C", MAGENTA, False),
    ("toolbox", "05", "TOOLBOX", "#05A8B8", "#023A45", CYAN, True),
    ("about", "06", "PLAYER PROFILE", "#B026FF", "#3A0A5C", PINK, False),
]:
    section(*args)
print("ok", sorted(p.name for p in OUT.iterdir() if p.suffix == ".svg"))
