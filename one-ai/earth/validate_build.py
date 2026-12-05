from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import tempfile

PAGE = Path("one-ai/earth/index.html")
html = PAGE.read_text(encoding="utf-8")

class PageAudit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.module_scripts = 0
        self.canvas_count = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "script" and attrs.get("type") == "module":
            self.module_scripts += 1
        if tag == "canvas":
            self.canvas_count += 1

audit = PageAudit()
audit.feed(html)
assert audit.module_scripts == 1, "Expected exactly one ES module game script"
assert audit.canvas_count >= 1, "Expected minimap canvas"
assert len(audit.ids) == len(set(audit.ids)), "Duplicate HTML id detected"
for required in ["THREE.WebGLRenderer", "function updatePlayer", "function updateCar",
                 "function updateNPCs", "function updateTraffic", "function drawMap",
                 "missionComplete", "Bluebird Café"]:
    assert required in html, f"Missing game system or mission marker: {required}"

match = re.search(r'<script\\s+type=["\\']module["\\']\\s*>(.*?)</script>', html, re.S)
assert match, "Could not extract the module script"
with tempfile.NamedTemporaryFile("w", suffix=".mjs", encoding="utf-8") as tmp:
    tmp.write(match.group(1))
    tmp.flush()
    subprocess.run(["node", "--check", tmp.name], check=True)

print("ONE AI: EARTH static audit passed")
print(f"HTML IDs: {len(audit.ids)} | module script: valid syntax | canvas elements: {audit.canvas_count}")
