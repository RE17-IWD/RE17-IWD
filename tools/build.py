"""Rebuild the README windows in assets/ from the pictures in tools/src/.

    python tools/build.py      (needs Pillow)
"""
import base64
import io
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "tools" / "src", ROOT / "assets"
BAR = 18
# legatum.png is page 1 of the paper with the contact lines left out.

# name, picture, title bar, width, height, crop box (None = whole picture), float delay
WINDOWS = [
    ("safejew", "safejew.jpg", "safejew.org", 400, 225, None, 0.0),
    ("firstserve", "firstserve.png", "re17-iwd.github.io/FirstServe", 400, 225, None, 1.3),
    ("fourth-trimester", "fourth-trimester.png", "fourth-trimester-nine.vercel.app", 400, 225, None, 2.6),
    ("potluck", "potluck.png", "potluck-block.vercel.app", 400, 225, None, 3.0),
    ("legatum", "legatum.png", "legatum-rankings.pdf", 400, 225, (110, 0, 990, 495), 2.1),
    ("conformal", "conformal.png", "scaffold-conformal.pdf", 400, 225, (80, 90, 1026, 622), 0.6),
]

for name, picture, title, w, h, box, delay in WINDOWS:
    im = Image.open(SRC / picture).convert("RGB")
    if box:
        im = im.crop(box)
    r = max(2 * w / im.width, 2 * h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS).crop((0, 0, 2 * w, 2 * h))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=82)
    data = base64.b64encode(buf.getvalue()).decode()
    (OUT / f"{name}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w + 16} {h + BAR + 24}" width="{w + 16}" height="{h + BAR + 24}">
<style>@keyframes f{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}.f{{animation:f 4.2s ease-in-out infinite;animation-delay:-{delay}s}}@media (prefers-reduced-motion:reduce){{.f{{animation:none}}}}</style>
<g class="f"><g transform="translate(7,8)">
<rect x="3" y="6" width="{w}" height="{h + BAR}" rx="8" fill="#0b1626" opacity=".35"/>
<clipPath id="c"><rect width="{w}" height="{h + BAR}" rx="8"/></clipPath>
<g clip-path="url(#c)"><rect width="{w}" height="{h + BAR}" fill="#1f3a5f"/>
<circle cx="10" cy="9" r="3" fill="#ff5f57"/><circle cx="20" cy="9" r="3" fill="#febc2e"/><circle cx="30" cy="9" r="3" fill="#28c840"/>
<rect x="42" y="3" width="{w - 50}" height="12" rx="6" fill="#14273f"/>
<text x="50" y="12" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="8" fill="#c9d4e5">{title}</text>
<image y="{BAR}" width="{w}" height="{h}" href="data:image/jpeg;base64,{data}"/></g></g></g></svg>
''')
    print(name, (OUT / f"{name}.svg").stat().st_size // 1024, "KB")
