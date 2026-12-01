"""Build the profile's matching SVG project and toolbox panels."""

from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import urlopen
from xml.sax.saxutils import escape

OUTPUT = Path(__file__).resolve().parents[1] / "assets"
CONTRIBUTIONS_URL = "https://github.com/users/Akshat1322/contributions"

STYLE = """
  .signal {
    stroke-dasharray: 13 87;
    animation: transmit 3.4s linear infinite;
  }
  .signal.slow { animation-duration: 5s; animation-delay: -2s; }
  .beacon { animation: glow 3s ease-in-out infinite; }
  .beacon.alt { animation-delay: -1.5s; }
  .sweep { animation: scan 3.7s ease-in-out infinite; }
  @keyframes transmit { to { stroke-dashoffset: -100; } }
  @keyframes glow {
    0%, 100% { opacity: .38; }
    50% { opacity: 1; }
  }
  @keyframes scan {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(62px); }
  }
"""


def panel(title, description, accent, art, height=116):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{height}" viewBox="0 0 960 {height}">
  <title>{escape(title)}</title>
  <desc>{escape(description)}</desc>
  <style>{STYLE}</style>
  <defs>
    <linearGradient id="background" x2="1" y2="1">
      <stop stop-color="#091225"/>
      <stop offset="1" stop-color="#16142d"/>
    </linearGradient>
    <radialGradient id="light">
      <stop stop-color="{accent}" stop-opacity=".17"/>
      <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="#86a9d3" fill-opacity=".25"/>
    </pattern>
    <clipPath id="frame"><rect width="960" height="{height}" rx="12"/></clipPath>
    <linearGradient id="scan" x2="0" y2="1">
      <stop stop-color="{accent}" stop-opacity="0"/>
      <stop offset="1" stop-color="{accent}" stop-opacity=".52"/>
    </linearGradient>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="960" height="{height}" fill="url(#background)"/>
    <ellipse cx="725" cy="{height // 2}" rx="263" ry="{height}" fill="url(#light)"/>
    <rect x="430" width="530" height="{height}" fill="url(#dots)"/>
    <rect x="8.5" y="8.5" width="943" height="{height - 17}" rx="6" fill="none" stroke="#738fbe" stroke-opacity=".34"/>
    <path d="M9 36V15Q9 9 15 9H44M916 {height - 9}h29q6 0 6-6v-21" stroke="{accent}" stroke-opacity=".75" fill="none"/>
    {art}
  </g>
</svg>
'''


def project_title(title, details, accent):
    return f'''<path d="M38 32h20" stroke="{accent}" stroke-width="2" stroke-linecap="round"/>
    <text x="37" y="70" fill="#f1f6ff" font-family="Segoe UI, system-ui, sans-serif" font-size="37" font-weight="730">{escape(title)}</text>
    <text x="39" y="93" fill="{accent}" font-family="Consolas, monospace" font-size="17">{escape(details)}</text>'''


VIGIL = '''
    <g fill="none" stroke-linecap="round" stroke-linejoin="round">
      <path d="M520 75H906M520 53H906M520 31H906" stroke="#7298b7" stroke-opacity=".23"/>
      <path d="M521 60H908" stroke="#72dbee" stroke-opacity=".5" stroke-dasharray="4 8"/>
      <path id="wave" pathLength="100" d="M521 65h37l12-9 11 16 16-14h43l17-4 15 15 18-20 21 12h30l14-9 12 16 16-32 13 17 12-11 17 9h79"/>
      <use href="#wave" stroke="#78d9f1" stroke-opacity=".52" stroke-width="2"/>
      <use href="#wave" class="signal" stroke="#c3faff" stroke-width="3"/>
      <circle class="beacon" cx="783" cy="36" r="5" fill="#a3f9ff"/>
    </g>'''

AWIP = '''
    <g fill="none" stroke-linecap="round" stroke-linejoin="round">
      <path id="flow" pathLength="100" d="M522 58h102q22 0 37-20t35-20h69q25 0 39 20t40 20h61"/>
      <path id="branch" pathLength="100" d="M522 58h102q22 0 37 20t35 20h69q25 0 39-20t40-20h61"/>
      <use href="#flow" stroke="#ac96f3" stroke-opacity=".55" stroke-width="2"/>
      <use href="#branch" stroke="#ac96f3" stroke-opacity=".55" stroke-width="2"/>
      <use href="#flow" class="signal" stroke="#e5d8ff" stroke-width="3"/>
      <use href="#branch" class="signal slow" stroke="#adffd9" stroke-width="3"/>
      <path d="M525 49l9 9-9 9-9-9Zm374 0 9 9-9 9-9-9Z" fill="#1b2341" stroke="#c1abfa" stroke-width="2"/>
      <circle class="beacon" cx="719" cy="18" r="4.5" fill="#d7c5ff"/>
      <circle class="beacon alt" cx="749" cy="98" r="4.5" fill="#aefbe4"/>
    </g>'''

VISION = '''
    <g fill="none" stroke="#87efcc">
      <path d="M556 40V23h17m73 0h17v17m0 36v17h-17m-73 0h-17V76M678 40V23h17m73 0h17v17m0 36v17h-17m-73 0h-17V76M800 40V23h17m73 0h17v17m0 36v17h-17m-73 0h-17V76" stroke-opacity=".53"/>
      <path d="M571 83l35-47 40 47Zm123-43 37-9 37 34-37 17-37-17Zm120 20 35-23 42 15-21 28-40-7Z" stroke-opacity=".38"/>
      <path d="M564 19h334v8H564Z" fill="url(#scan)" class="sweep" stroke="none"/>
      <rect x="714" y="43" width="36" height="28" rx="4" stroke-width="2" class="beacon"/>
      <circle cx="732" cy="57" r="4" fill="#b1ffdf" class="beacon alt" stroke="none"/>
    </g>'''


def toolbox():
    labels = ("Data", "Modeling", "Evaluation", "Interfaces")
    accents = ("#76e9dd", "#a9b9ff", "#c9b4ff", "#9bf1cd")
    nodes = []
    for index, (label, accent) in enumerate(zip(labels, accents)):
        x = 140 + 226 * index
        pulse = "beacon" if index % 2 == 0 else "beacon alt"
        nodes.append(f'''<g transform="translate({x} 43)">
      <circle r="11" fill="#111d35" stroke="{accent}" stroke-width="1.5"/>
      <circle r="4" class="{pulse}" fill="{accent}"/>
      <text y="37" text-anchor="middle" font-family="Segoe UI, system-ui, sans-serif" font-weight="650" font-size="27" fill="#e7f1ff">{label}</text>
    </g>''')
    return '''<g fill="none" stroke-linecap="round">
      <path id="pipeline" pathLength="100" d="M58 43H902"/>
      <use href="#pipeline" stroke="#5c7d9e" stroke-width="1.5" stroke-dasharray="3 5"/>
      <use href="#pipeline" class="signal" stroke="#73f0dd" stroke-width="2.5"/>
    </g>
    ''' + "\n    ".join(nodes)


class ContributionCalendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.levels = {}

    def handle_starttag(self, tag, attributes):
        if tag != "td":
            return
        cell = dict(attributes)
        if "data-date" in cell and "data-level" in cell:
            self.levels[date.fromisoformat(cell["data-date"])] = int(cell["data-level"])


def activity():
    calendar = ContributionCalendar()
    with urlopen(CONTRIBUTIONS_URL, timeout=20) as response:
        calendar.feed(response.read().decode("utf-8"))
    if len(calendar.levels) < 350:
        raise ValueError("GitHub did not return a full contribution calendar.")

    first, last = min(calendar.levels), max(calendar.levels)
    sunday = first - timedelta(days=(first.weekday() + 1) % 7)
    colors = ("#1d2c44", "#265566", "#338e93", "#55c6bc", "#a1f8df")
    cells, labels = [], []
    for day, level in sorted(calendar.levels.items()):
        week, weekday = divmod((day - sunday).days, 7)
        x, y = 53 + 16 * week, 69 + 12 * weekday
        cells.append(f'<rect x="{x}" y="{y}" width="12" height="9" rx="2" fill="{colors[level]}"/>')
        if 1 <= day.day <= 7 and weekday == 0 and x < 866:
            labels.append(f'<text x="{x}" y="59">{day.strftime("%b")}</text>')

    cell_markup = "\n      ".join(cells)
    label_markup = "\n      ".join(labels)
    artwork = f'''<text x="53" y="32" fill="#e9f2ff" font-family="Segoe UI, system-ui, sans-serif" font-size="21" font-weight="650">GitHub contributions</text>
    <text x="907" y="32" text-anchor="end" fill="#9bbad1" font-family="Consolas, monospace" font-size="17">Through {last.strftime("%d %b %Y")}</text>
    <g fill="#a7bfd7" font-family="Consolas, monospace" font-size="15">
      {label_markup}
    </g>
    <g>
      {cell_markup}
    </g>
    <path id="timeline" pathLength="100" d="M53 160H907" fill="none"/>
    <use href="#timeline" stroke="#536b91" stroke-opacity=".4"/>
    <use href="#timeline" class="signal slow" stroke="#8bffe2" stroke-width="2" stroke-linecap="round"/>
    <path d="M49 69h5v81h-5z" fill="#9effec" opacity=".35">
      <animateTransform attributeName="transform" type="translate" values="0 0;850 0" dur="7s" repeatCount="indefinite"/>
    </path>'''
    return panel(
        "Public GitHub contributions",
        f"Daily contribution levels from {first.isoformat()} through {last.isoformat()}.",
        "#7ee9d7",
        artwork,
        height=180,
    )


def main():
    specs = [
        ("vigil-panel.svg", "Vigil", "LLM behavior monitoring", "#92eaff", VIGIL),
        ("awip-panel.svg", "AWIP", "Machine learning workflows", "#c6b2ff", AWIP),
        ("vision-panel.svg", "Real-Time Defect Detection", "Explainable computer vision", "#99efcc", VISION),
    ]
    for filename, title, detail, accent, illustration in specs:
        content = panel(title, detail, accent, project_title(title, detail, accent) + illustration)
        (OUTPUT / filename).write_text(content, encoding="utf-8", newline="\n")
    (OUTPUT / "toolbox-panel.svg").write_text(
        panel("Toolbox", "Data, modeling, evaluation, and interfaces.", "#90e7df", toolbox(), height=102),
        encoding="utf-8",
        newline="\n",
    )
    (OUTPUT / "activity-panel.svg").write_text(activity(), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
