"""Dependency-free source checks; browser/device testing is still required."""
from html.parser import HTMLParser
from pathlib import Path
import re
import shutil
import subprocess
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = ["home", "composed", "gigs", "film", "artifice", "archive",
            "team", "production", "forum"]

class Site(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.sections, self.links, self.files = [], [], [], []
        self.attrs = {}
        self.in_nav = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
            self.attrs[a["id"]] = a
        if tag == "section":
            self.sections.append(a.get("id"))
        if tag == "nav":
            self.in_nav = True
        if tag == "a" and self.in_nav:
            self.links.append(a.get("href"))
        if tag == "script" and a.get("src"):
            self.files.append(a["src"].split("?")[0])
        if tag == "link" and a.get("rel") == "stylesheet":
            self.files.append(a["href"].split("?")[0])

    def handle_endtag(self, tag):
        if tag == "nav":
            self.in_nav = False

html = (ROOT / "index.html").read_text()
site = Site()
site.feed(html)
checks = {
    "All nine chapters retained in order": site.sections == EXPECTED,
    "Navigation matches chapters": site.links == ["#" + x for x in EXPECTED],
    "All HTML IDs unique": max(Counter(site.ids).values()) == 1,
    "Original scripts and V4 stylesheet present":
        {"content.js", "app.js", "community.js", "style.css", "v4-design.css"} <= set(site.files),
    "V4 stylesheet follows original": site.files.index("v4-design.css") > site.files.index("style.css"),
    "All linked local styles and scripts exist": all((ROOT / f).is_file() for f in site.files),
    "Record and scratch interaction retained": {"heroVinyl", "recordScratch"} <= set(site.ids),
    "Pause, sound toggle and hamburger removed": not {"recordSpin", "sound", "menuToggle"} & set(site.ids),
    "Forum and newsletter DOM hooks retained": {
        "commentForm", "subscribeForm", "privacyButton", "forumMode",
        "comments", "refreshComments", "subscribeStatus", "commentStatus"
    } <= set(site.ids),
    "Original media and fonts retained": all((ROOT / f).is_file() for f in (
        "adi-poduren.webp", "NotoSansTamil-Bold.ttf", "BebasNeue_400Regular.ttf"
    )),
}
for script in ("app.js", "community.js"):
    calls = set(re.findall(r"\$\(['\"]([^'\"]+)['\"]\)", (ROOT / script).read_text()))
    checks[f"{script} literal DOM lookups resolve"] = calls <= set(site.ids)
for css in ("style.css", "v4-design.css"):
    source = (ROOT / css).read_text()
    local = [u.strip("'\"") for u in re.findall(r"url\(([^)]+)\)", source)
             if not u.strip("'\"").startswith(("data:", "https:", "http:"))]
    checks[f"{css} local URL references exist"] = all((ROOT / f).is_file() for f in local)
checks["Reduced-motion stylesheet rule present"] = "prefers-reduced-motion:reduce" in (ROOT / "v4-design.css").read_text()
js = (ROOT / "app.js").read_text()
css = (ROOT / "v4-design.css").read_text()
checks["Audio unlocks on trusted gestures, no preference gate"] = (
    "if(e.isTrusted)unlock()" in js and "ek-chime" not in js and "if(!on" not in js
)
checks["Native wheel and stable navigation targets"] = (
    "addEventListener('wheel',clearPending,{passive:true})" in js
    and "wheelGlide" not in js and "tracks[i].getBoundingClientRect()" in js
)
checks["Animation frame scroll updates"] = "requestAnimationFrame(update)" in js
checks["Floating nav and mobile overflow rail"] = (
    "position: sticky; top: 12px" in css and "overflow-x: auto" in css
    and "#nav a.active" in css
)
checks["Vinyl rotation stays active while scratching"] = (
    ".turntable .vinyl.is-scratching { animation-play-state: running; }" in css
    and "animation-play-state: paused" not in css
)
checks["Continuous panels without forced stops or rotation"] = (
    "scroll-snap-type: none" in css and "if(reduced.matches)return;" in js
    and all(token not in js+css for token in ("spinLabels","record-pack","groove-passage","drawPassage"))
)
failed = [name for name, passed in checks.items() if not passed]
for name, passed in checks.items():
    print(f"{'PASS' if passed else 'FAIL'} {name}")
if shutil.which("node"):
    for script in ("app.js", "community.js", "content.js"):
        subprocess.run(["node", "--check", str(ROOT / script)], check=True)
        print(f"PASS JavaScript syntax — {script}")
else:
    print("SKIP JavaScript syntax — Node not found")
if failed:
    raise SystemExit(1)
print(f"PASS {len(checks)} source checks; manual browser QA still required")
