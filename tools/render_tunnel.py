"""Render the animated hyperspace banner as SVG. Requires only Python."""

from math import cos, sin, tau
from pathlib import Path
from random import Random

OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "profile-tunnel.svg"
WIDTH, HEIGHT = 960, 300
CX, CY = WIDTH / 2, HEIGHT / 2
GATE = (
    (-1, -.39), (-.81, -.72), (-.47, -1), (.47, -1),
    (.81, -.72), (1, -.39), (1, .39), (.81, .72),
    (.47, 1), (-.47, 1), (-.81, .72), (-1, .39),
)


def projected_gate(depth):
    scale = 168 / depth
    twist = .10 * sin(depth / 87)
    center_x = CX + 19 * sin(depth / 85)
    center_y = CY + 9 * sin(depth / 79)
    points = []
    for x, y in GATE:
        x, y = x * 375, y * 120
        px = center_x + scale * (x * cos(twist) - y * sin(twist))
        py = center_y + scale * (x * sin(twist) + y * cos(twist))
        points.append(f"{px:.1f},{py:.1f}")
    return "M" + " ".join(points) + "Z"


def gates():
    # Vary depth linearly so perspective naturally accelerates nearby gates.
    samples = 25
    paths = [projected_gate(490 - 420 * index / (samples - 1)) for index in range(samples)]
    values = ";".join(paths)
    rings = []
    for index in range(8):
        delay = -index * .75
        initial = paths[round(index * (samples - 1) / 8)]
        color = ("url(#cyan-gate)", "url(#violet-gate)")[index % 2]
        rings.append(f'''<path d="{initial}" fill="none" stroke="{color}" stroke-width="1.65" opacity=".3">
      <animate attributeName="d" values="{values}" dur="6s" begin="{delay:g}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;.26;.84;.52;0" keyTimes="0;.2;.72;.92;1" dur="6s" begin="{delay:g}s" repeatCount="indefinite"/>
    </path>''')
    return "\n    ".join(rings)


def starfield():
    rng = Random(1322)
    streaks = []
    for index in range(48):
        angle = tau * (index + rng.uniform(-.35, .35)) / 48
        x, y = 580 * cos(angle), 228 * sin(angle)
        start = rng.uniform(.29, .57)
        end = rng.uniform(.72, 1.11)
        length = rng.uniform(.035, .115)
        timing = rng.uniform(2.4, 4.5)
        phase = rng.uniform(-timing, 0)
        coordinates = (x * start, y * start, x * end, y * end)
        href = "#c1a6ff" if index % 3 == 0 else "#79f8f1"
        streaks.append(f'''<line x2="{x * length:.1f}" y2="{y * length:.1f}" stroke="{href}" stroke-width="{1.6 if index % 5 == 0 else 1}" opacity="0">
      <animateTransform attributeName="transform" type="translate" from="{CX + coordinates[0]:.1f} {CY + coordinates[1]:.1f}" to="{CX + coordinates[2]:.1f} {CY + coordinates[3]:.1f}" dur="{timing:.2f}s" begin="{phase:.2f}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;.78;0" keyTimes="0;.67;1" dur="{timing:.2f}s" begin="{phase:.2f}s" repeatCount="indefinite"/>
    </line>''')
    return "\n    ".join(streaks)


def main():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">
  <title>Akshat Sharma</title>
  <desc>Akshat Sharma is centered against neon gates and stars streaming through a hyperspace tunnel.</desc>
  <style>
    .charge {{
      stroke-dasharray: 10 90;
      animation: sweep 4s linear infinite;
    }}
    @keyframes sweep {{ to {{ stroke-dashoffset: -100; }} }}
  </style>
  <defs>
    <clipPath id="frame"><rect width="960" height="300" rx="16"/></clipPath>
    <radialGradient id="space">
      <stop stop-color="#202c56"/>
      <stop offset=".48" stop-color="#10183a"/>
      <stop offset="1" stop-color="#05091e"/>
    </radialGradient>
    <radialGradient id="magenta">
      <stop stop-color="#803ee4" stop-opacity=".4"/>
      <stop offset="1" stop-color="#803ee4" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="cyan">
      <stop stop-color="#0989ac" stop-opacity=".48"/>
      <stop offset="1" stop-color="#0989ac" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="cyan-gate" x2="1" y2="1">
      <stop stop-color="#d5a3ff"/>
      <stop offset=".45" stop-color="#807ef7"/>
      <stop offset="1" stop-color="#63fff0"/>
    </linearGradient>
    <linearGradient id="violet-gate" x2="1" y2="1">
      <stop stop-color="#8ebcff"/>
      <stop offset=".53" stop-color="#b378ff"/>
      <stop offset="1" stop-color="#82ecff"/>
    </linearGradient>
    <linearGradient id="name" x2="1" y2="0">
      <stop stop-color="#dbccff"/>
      <stop offset=".5" stop-color="#ffffff"/>
      <stop offset="1" stop-color="#baf8ff"/>
    </linearGradient>
    <radialGradient id="glass">
      <stop offset=".58" stop-color="#080d23"/>
      <stop offset="1" stop-color="#080d23" stop-opacity="0"/>
    </radialGradient>
    <path id="bracket" pathLength="100" d="M207 128v-22l21-18h504l21 18v22m0 43v22l-21 18H228l-21-18v-22"/>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="960" height="300" fill="url(#space)"/>
    <ellipse cx="143" cy="78" rx="398" ry="228" fill="url(#magenta)"/>
    <ellipse cx="824" cy="231" rx="415" ry="228" fill="url(#cyan)"/>
    <path d="M480 150 0 21m480 129L0 279m480-129L117 0m363 150L117 300m363-150L843 0M480 150 843 300M480 150 960 21M480 150 960 279M480 150H0m480 0h480"
          fill="none" stroke="#8a9dda" stroke-width="1" opacity=".19"/>
    {gates()}
    <g stroke-linecap="round">
      {starfield()}
    </g>
    <ellipse cx="480" cy="150" rx="362" ry="119" fill="url(#glass)"/>
    <use href="#bracket" fill="none" stroke="#7e90d0" opacity=".26"/>
    <use href="#bracket" fill="none" stroke="#9cf9ff" class="charge" opacity=".7" stroke-linecap="round"/>
    <path d="M447 107h19m28 0h19" fill="none" stroke="#9cb5ef" stroke-opacity=".68"/>
    <path d="m480 102 5 5-5 5-5-5Z" fill="#bafcff"/>
    <text x="480" y="168" fill="url(#name)" font-family="Segoe UI, system-ui, sans-serif"
          font-size="66" font-weight="780" text-anchor="middle">Akshat Sharma</text>
    <text x="480" y="198" fill="#a9cdee" font-family="Consolas, monospace" font-size="21"
          letter-spacing="1.5" text-anchor="middle">@Akshat1322</text>
    <rect x="10.5" y="10.5" width="939" height="279" rx="9" fill="none" stroke="#8294ca" stroke-opacity=".36"/>
    <path d="M11 38V17l6-6h44m838 0h44l6 6v21M11 262v21l6 6h44m838 0h44l6-6v-21"
          fill="none" stroke="url(#cyan-gate)" stroke-opacity=".82"/>
  </g>
</svg>
'''
    OUTPUT.write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
