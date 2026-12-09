#!/usr/bin/env python3
"""Holt die Gewinnlisten des Lionsclub-Adventskalenders und schreibt data/draws.json.

Aufbau der Lionsclub-Seite:
  <h2>9. Dezember</h2>
  <h3>Preisname im Wert von je 20 €</h3>
  <p>02432, 02545, ...</p>      oder   <p>Endziffer 7</p>

Aufruf:  python scripts/update.py            (holt die Seite aus dem Netz)
         python scripts/update.py datei.html (liest eine gespeicherte Seite, zum Testen)
"""
import json
import re
import sys
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

URL = "https://lionsclub-pfaffenhofen.de/adventskalender-2026/"
OUT = Path(__file__).resolve().parent.parent / "data" / "draws.json"


class Blocks(HTMLParser):
    """Sammelt (tag, text) für jedes h2, h3 und p der Seite."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks, self.tag, self.buf = [], None, []

    def handle_starttag(self, tag, attrs):
        if tag in ("h2", "h3", "p"):
            self._flush()
            self.tag, self.buf = tag, []
        elif tag == "br" and self.tag:
            self.buf.append(" ")

    def handle_endtag(self, tag):
        if tag == self.tag:
            self._flush()

    def handle_data(self, data):
        if self.tag:
            self.buf.append(data)

    def _flush(self):
        if self.tag:
            text = re.sub(r"\s+", " ", "".join(self.buf)).strip()
            if text:
                self.blocks.append((self.tag, text))
        self.tag, self.buf = None, []


def parse(html):
    p = Blocks()
    p.feed(html)
    p.close()
    draws, day, prize = [], None, ""
    for tag, text in p.blocks:
        m = re.fullmatch(r"(\d{1,2})\.\s*Dezember", text)
        if tag == "h2":
            day = int(m.group(1)) if m and 1 <= int(m.group(1)) <= 24 else None
            prize = ""
            continue
        if day is None:
            continue
        if tag == "h3":
            prize = text
            continue
        e = re.fullmatch(r"Endziffern?\s+([\d,\sund]+)", text, re.I)
        if e:
            draws.append({"day": day, "prize": prize, "nums": [], "endz": re.findall(r"\d", e.group(1))})
        elif re.fullmatch(r"[\d,;\s]+", text):
            nums = re.findall(r"\b\d{5}\b", text)
            if nums:
                draws.append({"day": day, "prize": prize, "nums": nums, "endz": None})
    return draws


def fetch():
    req = urllib.request.Request(URL, headers={
        "User-Agent": "Mozilla/5.0 (Adventskalender-Gewinncheck; privat)",
        "Cache-Control": "no-cache",
    })
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", errors="replace")


def main():
    html = Path(sys.argv[1]).read_text(encoding="utf-8") if len(sys.argv) > 1 else fetch()
    draws = parse(html)
    if not draws:
        sys.exit("Keine Gewinnlisten gefunden – hat sich der Aufbau der Seite geändert?")
    last = max(d["day"] for d in draws)

    old_last, old_count = 0, 0
    if OUT.exists():
        try:
            old = json.loads(OUT.read_text(encoding="utf-8"))
            old_last = old.get("lastDay", 0)
            old_count = sum(len(d["nums"]) for d in old.get("draws", []))
        except (ValueError, KeyError):
            pass
    new_count = sum(len(d["nums"]) for d in draws)
    if last < old_last or (last == old_last and new_count <= old_count):
        print(f"Nichts Neues (gespeichert bis {old_last}. Dezember).")
        return

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps({
        "lastDay": last,
        "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "draws": draws,
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Aktualisiert: {len(draws)} Gewinnlisten bis {last}. Dezember.")


if __name__ == "__main__":
    main()
