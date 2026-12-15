"""Prüft index.html gegen die Spec. Aufruf: python3 tests/check.py"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "docs/superpowers/specs/2026-12-15-buch-seite-design.md"
COLORS = {"#FFFFFF", "#FFF9D6", "#378ADD", "#1F5FA8", "#F5C542", "#1F2933"}


class Page(HTMLParser):
    """Sammelt Textblöcke, Überschriften und Tags, ohne <style> und <svg>."""

    def __init__(self):
        super().__init__()
        self.blocks, self.headings, self.tags = [], [], []
        self.skip, self.open, self.body = 0, None, False

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
        if tag == "body":
            self.body = True
        if tag in ("style", "svg", "title"):
            self.skip += 1
        elif tag in ("h1", "h2", "h3", "p"):
            self.open = [tag, ""]

    def handle_endtag(self, tag):
        if tag in ("style", "svg", "title"):
            self.skip -= 1
        elif self.open and tag == self.open[0]:
            text = " ".join(self.open[1].split())
            self.blocks.append(text)
            if tag != "p":
                self.headings.append((tag, text))
            self.open = None

    def handle_data(self, data):
        if self.open and not self.skip:
            self.open[1] += data
        elif self.body and not self.skip and data.strip():
            self.blocks.append(" ".join(data.split()))


def spec_texts():
    part = SPEC.read_text(encoding="utf-8").split("## Texte")[1].split("## Design")[0]
    field = lambda name: re.search(rf"\*\*{name}:\*\* (.+)", part).group(1)
    paras = lambda a, b: [p for p in part.split(a)[1].split(b)[0].split("\n\n") if p.strip()]
    clean = lambda items: [" ".join(p.split()) for p in items]
    return (
        [field("Titel"), field("Untertitel"), field("Termin"), "Das Buch"]
        + clean(paras("**Das Buch:**", "**Über mich:**"))
        + ["Über mich"]
        + clean(paras("**Über mich:**", "**Kontakt:**"))
        + [field("Kontakt")]
    )


def main():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    page = Page()
    page.feed(html)
    names = [t for t, _ in page.tags]
    metas = {a.get("name") or a.get("property"): a.get("content") for t, a in page.tags if t == "meta"}
    fonts = re.findall(r"url\([\"']?([^\"')]+)", html)
    addresses = [u for u in re.findall(r"(?:https?:)?//[^\s\"'<>)]+", html) if "www.w3.org/" not in u]
    css = "".join(re.findall(r"<style>(.*?)</style>", html, re.S))
    used = {c.upper() for c in re.findall(r"#[0-9a-fA-F]{3,8}\b", html)}
    # Farben stehen nur als Variablen in :root, überall sonst ist var(...) Pflicht.
    direct = re.findall(r"(?:^|[\s;{])(?:color|background(?:-color)?|border(?:-\w+)*|fill|box-shadow)\s*:\s*([^;}]+)", css)
    direct = [v for v in direct if "var(--" not in v and not re.fullmatch(r"[\d.]+(?:px|rem)", v.strip())]

    checks = {
        "Texte wortwörtlich und in Reihenfolge": page.blocks == spec_texts(),
        "Überschriften in richtiger Ordnung": [h[0] for h in page.headings] == ["h1", "h2", "h2"],
        "nur Farben aus der Spec": used <= COLORS and not direct and "style=" not in html,
        "keine fremden Adressen": not addresses,
        "kein Skript": "script" not in names,
        "noindex gesetzt": "noindex" in (metas.get("robots") or ""),
        "Beschreibung und Vorschautexte": all(metas.get(k) for k in ("description", "og:title", "og:description")),
        "Sprache Deutsch": any(t == "html" and a.get("lang") == "de" for t, a in page.tags),
        "Cover mit Textbeschreibung": any(t == "img" and a.get("alt") and (ROOT / a["src"]).is_file() for t, a in page.tags),
        "Schrift relativ eingebunden und vorhanden": bool(fonts) and all(not f.startswith("/") and (ROOT / f).is_file() for f in fonts),
        "Schriftlizenz vorhanden": (ROOT / "fonts/OFL.txt").is_file(),
    }
    for name, ok in checks.items():
        print("OK    " if ok else "FEHLER", name)
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
