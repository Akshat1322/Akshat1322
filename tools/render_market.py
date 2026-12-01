"""Draw the EQUILYTICS flyover from an illustrative OHLC price series."""

from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "equilytics-flyover.svg"

# Illustrative open, high, low, and close values.
CANDLES = (
    (16, 24, 12, 22), (22, 30, 19, 27), (27, 31, 20, 23),
    (23, 35, 21, 32), (32, 40, 27, 37), (37, 39, 28, 31),
    (31, 42, 28, 40), (40, 49, 35, 45), (45, 48, 36, 39),
    (39, 53, 36, 49), (49, 58, 46, 54), (54, 57, 44, 47),
    (47, 62, 43, 59), (59, 66, 55, 63), (63, 68, 53, 57),
    (57, 74, 55, 71), (71, 79, 68, 76), (76, 81, 70, 74),
)
SERIES_DEPTH = 1.07
SCAN_START, SCAN_END, SCAN_PERIOD = -.8, 17.8, 5


def project(x, depth, height=0):
    scale = 1 / (1 + .19 * depth)
    px = 480 + (49 * x - 416 + 23 * depth) * scale
    py = 229 - (24 * depth + .62 * x + 2.16 * height) * scale
    return f"{px:.1f},{py:.1f}"


def path(points, close=False):
    return "M" + " ".join(points) + ("Z" if close else "")


def plane():
    lines = []
    for x in range(-2, 20):
        lines.append(path([project(x, 0), project(x, 4.5)]))
    for index in range(10):
        depth = index / 2
        lines.append(path([project(-2, depth), project(19, depth)]))
    return " ".join(lines)


def candle(index, prices):
    opening, high, low, closing = prices
    up = closing >= opening
    body_top, body_bottom = max(opening, closing), min(opening, closing)
    near, far = SERIES_DEPTH, SERIES_DEPTH + .29
    left, right = index - .26, index + .26
    front_top_left = project(left, near, body_top)
    front_top_right = project(right, near, body_top)
    front_bottom_left = project(left, near, body_bottom)
    front_bottom_right = project(right, near, body_bottom)
    far_top_left = project(left, far, body_top)
    far_top_right = project(right, far, body_top)
    far_bottom_right = project(right, far, body_bottom)
    front = path([front_top_left, front_top_right, front_bottom_right, front_bottom_left], close=True)
    cap = path([front_top_left, front_top_right, far_top_right, far_top_left], close=True)
    flank = path([front_top_right, far_top_right, far_bottom_right, front_bottom_right], close=True)
    wick = path([project(index, near, low), project(index, near, high)])
    hue, top, side = ("mint", "#adfff0", "#246677") if up else ("violet", "#ffc0ec", "#66366e")
    shadow = path([project(left, near), project(right, near), project(right, far), project(left, far)], close=True)
    glow = path([project(index, near), project(index, near, high)])
    arrival = SCAN_PERIOD * (index - SCAN_START) / (SCAN_END - SCAN_START)
    return f'''<g>
      <path d="{shadow}" fill="{top}" opacity=".24"/>
      <path d="{glow}" fill="none" stroke="{top}" stroke-width="1.5" stroke-dasharray="3 5" opacity="0">
        <animate attributeName="opacity" values="0;.52;0;0" keyTimes="0;.035;.19;1"
                 dur="{SCAN_PERIOD}s" begin="{arrival - SCAN_PERIOD - .15:.2f}s" repeatCount="indefinite"/>
      </path>
      <path d="{wick}" fill="none" stroke="{top}" stroke-width="1.4" opacity=".77"/>
      <path d="{front}" fill="url(#{hue})" stroke="{top}" stroke-opacity=".5" stroke-width=".7"/>
      <path d="{flank}" fill="{side}" stroke="{top}" stroke-opacity=".42" stroke-width=".7"/>
      <path d="{cap}" fill="{top}" opacity=".91"/>
    </g>'''


def scanner():
    frames = []
    for index in range(19):
        x = SCAN_START + (SCAN_END - SCAN_START) * index / 18
        frames.append(path([
            project(x, .1),
            project(x, 4.25),
            project(x, 4.25, 85),
            project(x, .1, 85),
        ], close=True))
    values = ";".join(frames)
    return f'''<path d="{frames[0]}" fill="url(#scan)" stroke="#a0ffed" stroke-width="1" opacity="0">
      <animate attributeName="d" values="{values}" dur="{SCAN_PERIOD}s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0;.62;.62;0" keyTimes="0;.12;.84;1" dur="{SCAN_PERIOD}s" repeatCount="indefinite"/>
    </path>'''


def main():
    series = path([project(index, SERIES_DEPTH, prices[-1]) for index, prices in enumerate(CANDLES)])
    candlesticks = "\n    ".join(candle(index, prices) for index, prices in enumerate(CANDLES))
    last = project(len(CANDLES) - 1, SERIES_DEPTH, CANDLES[-1][-1])
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="246" viewBox="0 0 960 246">
  <title>EQUILYTICS market flyover</title>
  <desc>A neon scan plane moves through projected 3D candlesticks as a signal follows their illustrative closing prices.</desc>
  <style>
    .trace {{
      stroke-dasharray: 13 87;
      animation: run 3.5s linear infinite;
    }}
    @keyframes run {{ to {{ stroke-dashoffset: -100; }} }}
  </style>
  <defs>
    <clipPath id="frame"><rect width="960" height="246" rx="13"/></clipPath>
    <linearGradient id="background" x2="1" y2="1">
      <stop stop-color="#080d22"/>
      <stop offset=".55" stop-color="#15142e"/>
      <stop offset="1" stop-color="#071d2e"/>
    </linearGradient>
    <radialGradient id="horizon">
      <stop stop-color="#2b79a1" stop-opacity=".40"/>
      <stop offset="1" stop-color="#2b79a1" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="mint" x2="0" y2="1">
      <stop stop-color="#64e9d1"/>
      <stop offset="1" stop-color="#215970"/>
    </linearGradient>
    <linearGradient id="violet" x2="0" y2="1">
      <stop stop-color="#e594dc"/>
      <stop offset="1" stop-color="#67467e"/>
    </linearGradient>
    <linearGradient id="scan" x1="0" y1="1" x2="1" y2="0">
      <stop stop-color="#64fbe2" stop-opacity=".41"/>
      <stop offset="1" stop-color="#8f95ff" stop-opacity=".08"/>
    </linearGradient>
    <linearGradient id="fade-grid" x2="0" y2="1">
      <stop stop-color="#9b89d6" stop-opacity=".08"/>
      <stop offset="1" stop-color="#99c5ed" stop-opacity=".55"/>
    </linearGradient>
    <path id="price" d="{series}" pathLength="100"/>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="960" height="246" fill="url(#background)"/>
    <ellipse cx="672" cy="145" rx="390" ry="136" fill="url(#horizon)"/>
    <path d="{plane()}" fill="none" stroke="url(#fade-grid)" stroke-width="1" opacity=".7"/>
    <path d="M18 178H940M18 119H940M18 60H940" stroke="#97afd6" stroke-opacity=".14" stroke-dasharray="2 8"/>
    {candlesticks}
    {scanner()}
    <use href="#price" fill="none" stroke="#72cbbc" stroke-width="1.6" opacity=".58" stroke-linejoin="round"/>
    <use href="#price" fill="none" stroke="#b4ffed" stroke-width="8" opacity=".13" class="trace" stroke-linecap="round"/>
    <use href="#price" fill="none" stroke="#e3fff9" stroke-width="2.5" class="trace" stroke-linecap="round"/>
    <g transform="translate({last})">
      <circle r="3.5" fill="#efffff"/>
      <circle r="8" fill="none" stroke="#9fffee" opacity=".7">
        <animate attributeName="r" values="4;19" dur="2.1s" repeatCount="indefinite"/>
        <animate attributeName="opacity" values=".8;0" dur="2.1s" repeatCount="indefinite"/>
      </circle>
    </g>
    <path d="M29 26h29m-29 0v24m902 170h-29m29 0v-24" stroke="#9af7e9" stroke-opacity=".8" fill="none"/>
    <text x="43" y="48" fill="#b8cae9" font-family="Consolas, monospace" font-size="17" letter-spacing="1">ILLUSTRATIVE PRICE SERIES</text>
    <rect x="9.5" y="9.5" width="941" height="227" rx="7" fill="none" stroke="#8198c5" stroke-opacity=".31"/>
  </g>
</svg>
'''
    OUTPUT.write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
