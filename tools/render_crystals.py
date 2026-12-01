"""Project a pair of rotating crystals and a flowing ribbon into an animated SVG."""

from math import cos, sin, tau
from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "profile-crystals.svg"
STEPS = 30
DURATION = "6.4s"
SIDES = 5


def svg_path(points, closed=False):
    return "M" + " ".join(f"{x:.1f},{y:.1f}" for x, y in points) + ("Z" if closed else "")


def animate(attribute, frames):
    values = ";".join([*frames, frames[0]])
    return f'<animate attributeName="{attribute}" dur="{DURATION}" repeatCount="indefinite" values="{values}"/>'


def crystal_vertices():
    vertices = [(0, -91, 0)]
    for height, radius, offset in ((-27, 54, 0), (31, 48, .22)):
        for side in range(SIDES):
            angle = tau * side / SIDES + offset
            vertices.append((radius * cos(angle), height, radius * sin(angle)))
    vertices.append((0, 87, 0))
    faces = []
    for side in range(SIDES):
        next_side = (side + 1) % SIDES
        upper, next_upper = 1 + side, 1 + next_side
        lower, next_lower = upper + SIDES, next_upper + SIDES
        faces.extend([
            (0, upper, next_upper),
            (upper, lower, next_lower),
            (upper, next_lower, next_upper),
            (len(vertices) - 1, next_lower, lower),
        ])
    return vertices, faces


def project_crystal(vertex, phase, center, direction):
    x, y, z = vertex
    turn = direction * phase + .27
    x, z = x * cos(turn) + z * sin(turn), z * cos(turn) - x * sin(turn)
    tilt = direction * (.16 + .22 * sin(phase))
    y, z = y * cos(tilt) - z * sin(tilt), y * sin(tilt) + z * cos(tilt)
    scale = 1 / (1 - z / 420)
    px = center + (x * .98 + y * .18 * direction) * scale
    py = 148 + (y + 6 * sin(phase)) * scale
    return px, py


def signed_area(polygon):
    return sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(polygon, polygon[1:] + polygon[:1])) / 2


def crystal(center, direction, palette):
    vertices, faces = crystal_vertices()
    frames = [
        [project_crystal(vertex, tau * frame / STEPS, center, direction) for vertex in vertices]
        for frame in range(STEPS)
    ]

    panels = []
    for index, face in enumerate(faces):
        polygons = [[frame[vertex] for vertex in face] for frame in frames]
        paths = [svg_path(points, closed=True) for points in polygons]
        shades = [f"{.17 + .57 * max(0.0, min(1.0, signed_area(points) / 1800)):.3f}" for points in polygons]
        color = palette[index % len(palette)]
        panels.append(f'''<path d="{paths[0]}" fill="{color}" stroke="{palette[-1]}" stroke-width="1.1" opacity="{shades[0]}">
      {animate("d", paths)}
      {animate("opacity", shades)}
    </path>''')
    return "\n    ".join(panels)


def ribbon():
    strands = []
    for strand in range(12):
        paths = []
        for frame in range(STEPS):
            phase = tau * frame / STEPS
            points = []
            for sample in range(37):
                u = sample / 36
                envelope = 23 + 28 * sin(u * tau / 2)
                center = 147 + 31 * sin(2 * tau * u + phase)
                spread = envelope * sin(tau * strand / 12 + 2.3 * tau * u - phase)
                points.append((24 + 912 * u, center + spread))
            paths.append(svg_path(points))
        opacity = ".45" if strand % 3 == 0 else ".21"
        strands.append(f'''<path d="{paths[0]}" fill="none" stroke="url(#glow-line)" stroke-width="1.2" opacity="{opacity}">
      {animate("d", paths)}
    </path>''')
    return "\n    ".join(strands)


def main():
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="300" viewBox="0 0 960 300">
  <title>Akshat Sharma</title>
  <desc>Two rotating faceted crystals are connected by a flowing ribbon of light around the centered name.</desc>
  <style>
    .pulse {{
      stroke-dasharray: 16 84;
      animation: flow 3.2s linear infinite;
    }}
    .pulse.reverse {{ animation-direction: reverse; animation-delay: -1.6s; }}
    @keyframes flow {{ to {{ stroke-dashoffset: -100; }} }}
  </style>
  <defs>
    <clipPath id="frame"><rect width="960" height="300" rx="16"/></clipPath>
    <linearGradient id="background" x2="1" y2="1">
      <stop stop-color="#100c26"/>
      <stop offset=".52" stop-color="#0a1326"/>
      <stop offset="1" stop-color="#081a27"/>
    </linearGradient>
    <radialGradient id="purple-glow">
      <stop stop-color="#834eff" stop-opacity=".51"/>
      <stop offset="1" stop-color="#834eff" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="cyan-glow">
      <stop stop-color="#24bcae" stop-opacity=".38"/>
      <stop offset="1" stop-color="#24bcae" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="center-glass">
      <stop offset=".58" stop-color="#0a1225" stop-opacity=".95"/>
      <stop offset="1" stop-color="#0a1225" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="glow-line" gradientUnits="userSpaceOnUse" x1="24" x2="936">
      <stop stop-color="#c391ff"/>
      <stop offset=".53" stop-color="#819cff"/>
      <stop offset="1" stop-color="#68f8da"/>
    </linearGradient>
    <linearGradient id="name" x2="1" y2="0">
      <stop stop-color="#e7d8ff"/>
      <stop offset=".52" stop-color="#fff"/>
      <stop offset="1" stop-color="#c0fff1"/>
    </linearGradient>
    <pattern id="grid" width="23" height="23" patternUnits="userSpaceOnUse">
      <path d="M0 23V0H23" fill="none" stroke="#9ab3d7" stroke-opacity=".13"/>
      <circle r="1.15" cx="1" cy="1" fill="#adacdf" fill-opacity=".27"/>
    </pattern>
    <path id="left-orbit" pathLength="100" d="M49 164c-14-24 26-59 86-78s122-20 132 4-29 58-91 77-113 21-127-3Z"/>
    <path id="right-orbit" pathLength="100" d="M911 164c14-24-26-59-86-78s-122-20-132 4 29 58 91 77 113 21 127-3Z"/>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="960" height="300" fill="url(#background)"/>
    <ellipse cx="142" cy="158" rx="208" ry="185" fill="url(#purple-glow)"/>
    <ellipse cx="818" cy="158" rx="212" ry="185" fill="url(#cyan-glow)"/>
    <rect width="960" height="300" fill="url(#grid)"/>
    {ribbon()}
    <g fill="none">
      <use href="#left-orbit" stroke="#c8a6ff" opacity=".35"/>
      <use href="#right-orbit" stroke="#86e9da" opacity=".37"/>
    </g>
    {crystal(150, 1, ("#5842aa", "#7051b2", "#9d78df", "#d2b0ff"))}
    {crystal(810, -1, ("#245e70", "#338c91", "#50b7ad", "#a2fff0"))}
    <use href="#left-orbit" class="pulse" fill="none" stroke="#e1c7ff" stroke-width="2.2" stroke-linecap="round"/>
    <use href="#right-orbit" class="pulse reverse" fill="none" stroke="#b4fff0" stroke-width="2.2" stroke-linecap="round"/>
    <ellipse cx="480" cy="150" rx="327" ry="117" fill="url(#center-glass)"/>
    <path d="M430 94h35m30 0h35" stroke="#abb8e5" stroke-opacity=".63"/>
    <path d="m480 89 5 5-5 5-5-5Z" fill="#d3e8ff"/>
    <text x="480" y="165" text-anchor="middle" fill="url(#name)" font-family="Segoe UI, system-ui, sans-serif"
          font-size="64" font-weight="780">Akshat Sharma</text>
    <text x="480" y="199" text-anchor="middle" fill="#b2cce9" font-family="Consolas, monospace"
          font-size="21" letter-spacing="1.5">@Akshat1322</text>
    <rect x="10.5" y="10.5" width="939" height="279" rx="8" fill="none" stroke="#809ace" stroke-opacity=".32"/>
    <path d="M11 55V17q0-6 6-6h53m820 0h53q6 0 6 6v38M11 245v38q0 6 6 6h53m820 0h53q6 0 6-6v-38"
          fill="none" stroke="url(#glow-line)" stroke-width="1.3" stroke-opacity=".77"/>
  </g>
</svg>
'''
    OUTPUT.write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
