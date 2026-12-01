"""Build the animated SVG banner from a projected 3D mesh."""

from math import cos, sin, sqrt, tau
from pathlib import Path

FRAMES = 40
STATIONS = 72
SIDES = 6
OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "profile-knot.svg"


def torus_knot(t):
    radius = 66 + 26 * cos(3 * t)
    return (radius * cos(2 * t), radius * sin(2 * t), 26 * sin(3 * t))


def mesh():
    sections = []
    for step in range(STATIONS):
        t = tau * step / STATIONS
        x, y, z = torus_knot(t)
        before = torus_knot(t - 0.001)
        after = torus_knot(t + 0.001)
        tx, ty, tz = (end - start for start, end in zip(before, after))
        length = sqrt(tx * tx + ty * ty + tz * tz)
        tx, ty, tz = tx / length, ty / length, tz / length
        horizontal = sqrt(tx * tx + ty * ty)
        nx, ny = ty / horizontal, -tx / horizontal
        bx, by, bz = -tz * ny, tz * nx, tx * ny - ty * nx
        sections.append([
            (
                x + 12 * (nx * cos(angle) + bx * sin(angle)),
                y + 12 * (ny * cos(angle) + by * sin(angle)),
                z + 12 * bz * sin(angle),
            )
            for angle in (tau * side / SIDES for side in range(SIDES))
        ])
    return sections


def project(point, phase):
    x, y, z = point
    turn = phase + 0.24
    x, z = x * cos(turn) + z * sin(turn), z * cos(turn) - x * sin(turn)
    tilt = 0.4 + 0.22 * sin(phase)
    y, z = y * cos(tilt) - z * sin(tilt), y * sin(tilt) + z * cos(tilt)
    scale = 1.11 / (1 - z / 530)
    return f"{704 + x * scale:.1f},{143 + y * scale:.1f}"


def closed_path(points):
    return "M" + " ".join(points) + "Z"


def animated_path(paths, attributes):
    values = ";&#10;".join([*paths, paths[0]])
    return (
        f'<path {attributes} d="{paths[0]}">\n'
        f'  <animate attributeName="d" dur="5.6s" repeatCount="indefinite" values="{values}"/>\n'
        f'</path>'
    )


def wireframe():
    positions = mesh()
    ribbons, ribs, spine = [], [], []
    for frame in range(FRAMES):
        phase = tau * frame / FRAMES
        points = [[project(point, phase) for point in section] for section in positions]
        ribbons.append(" ".join(closed_path(section[side] for section in points) for side in range(SIDES)))
        ribs.append(" ".join(closed_path(section) for section in points[::4]))
        spine.append(closed_path(project(torus_knot(tau * step / STATIONS), phase) for step in range(STATIONS)))

    return "\n".join([
        animated_path(spine, 'id="spine" fill="none"'),
        animated_path(ribs, 'stroke="#a2f7eb" stroke-opacity=".45" stroke-width=".9"'),
        animated_path(ribbons, 'stroke="url(#wire)" stroke-opacity=".88" stroke-width="1.1"'),
    ])


def main():
    geometry = wireframe()
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="284" viewBox="0 0 960 284">
  <title>Akshat Sharma</title>
  <desc>A three-dimensional wireframe knot rotates while pulses travel around its orbits.</desc>
  <style>
    .orbit-pulse {{
      stroke-dasharray: 10 90;
      animation: orbit 3.6s linear infinite;
    }}
    .orbit-pulse.alt {{ animation-duration: 5s; animation-delay: -2.1s; }}
    .star {{ animation: twinkle 3s ease-in-out infinite; }}
    .star.alt {{ animation-delay: -1.5s; }}
    .floor-signal {{
      stroke-dasharray: 19 81;
      animation: orbit 4.3s linear infinite reverse;
    }}
    @keyframes orbit {{ to {{ stroke-dashoffset: -100; }} }}
    @keyframes twinkle {{
      0%, 100% {{ opacity: .36; }}
      50% {{ opacity: 1; }}
    }}
  </style>
  <defs>
    <linearGradient id="surface" x2="1" y2="1">
      <stop stop-color="#070e1f"/>
      <stop offset="1" stop-color="#1b1434"/>
    </linearGradient>
    <radialGradient id="glow">
      <stop stop-color="#136d79" stop-opacity=".63"/>
      <stop offset="1" stop-color="#136d79" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="wire" gradientUnits="userSpaceOnUse" x1="582" y1="208" x2="819" y2="64">
      <stop stop-color="#ae8eff"/>
      <stop offset=".49" stop-color="#79aaf9"/>
      <stop offset="1" stop-color="#8fffe3"/>
    </linearGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M0 24V0H24" fill="none" stroke="#90a4d0" stroke-opacity=".13"/>
    </pattern>
    <clipPath id="rounded"><rect width="960" height="284" rx="16"/></clipPath>
    <path id="orbit-wide" pathLength="100" d="M502 179a213 72 -14 1 1 413 -103a213 72 -14 1 1 -413 103Z"/>
    <path id="orbit-tall" pathLength="100" d="M541 58a178 72 23 1 1 328 139a178 72 23 1 1 -328 -139Z"/>
    <path id="floor" pathLength="100" d="M450 277L634 176H754L936 277"/>
  </defs>
  <g clip-path="url(#rounded)">
    <rect width="960" height="284" fill="url(#surface)"/>
    <ellipse cx="717" cy="142" rx="251" ry="206" fill="url(#glow)"/>
    <rect x="452" width="508" height="284" fill="url(#grid)" opacity=".5"/>
    <g fill="none" stroke="#6b82bd" stroke-opacity=".29">
      <path d="M450 277l184-101M510 277l148-101M571 277l111-101M632 277l74-101M693 277l37-101M754 277V176M815 277l-61-101M875 277L754 176M936 277L754 176M478 262h430M520 239h347M556 219h276M588 202h213M614 187h160"/>
      <use href="#floor" class="floor-signal" stroke="#6bf1df" stroke-opacity=".62" stroke-width="1.2"/>
    </g>
    <g fill="none">
      <use href="#orbit-wide" stroke="#61dacd" stroke-opacity=".24"/>
      <use href="#orbit-tall" stroke="#b397ff" stroke-opacity=".3"/>
      <use href="#orbit-wide" class="orbit-pulse" stroke="#83ffe7" stroke-width="2.2" stroke-linecap="round"/>
      <use href="#orbit-tall" class="orbit-pulse alt" stroke="#c7b4ff" stroke-width="2" stroke-linecap="round"/>
      <g fill="none" stroke-linecap="round" stroke-linejoin="round">
        {geometry}
        <use href="#spine" stroke="#66c9ec" stroke-opacity=".14" stroke-width="9"/>
      </g>
    </g>
    <g fill="#a7e9e7">
      <circle class="star" cx="492" cy="99" r="2.3"/>
      <circle class="star alt" cx="541" cy="231" r="3"/>
      <circle class="star" cx="854" cy="237" r="2"/>
      <circle class="star alt" cx="882" cy="43" r="3"/>
      <circle class="star" cx="921" cy="183" r="2.6"/>
    </g>
    <path d="M65 58h44" stroke="#81f5da" stroke-width="2.5" stroke-linecap="round"/>
    <text x="60" y="125" fill="#f4f8ff" font-family="Segoe UI, system-ui, sans-serif" font-size="73" font-weight="750">Akshat</text>
    <text x="60" y="192" fill="#f4f8ff" font-family="Segoe UI, system-ui, sans-serif" font-size="73" font-weight="750">Sharma</text>
    <text x="65" y="233" fill="#adbfdd" font-family="Consolas, monospace" font-size="23">@Akshat1322</text>
    <rect x="10.5" y="10.5" width="939" height="263" rx="9" fill="none" stroke="#8097c2" stroke-opacity=".31"/>
  </g>
</svg>
'''
    OUTPUT.write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
