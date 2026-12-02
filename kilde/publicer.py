#!/usr/bin/env python3
"""Lægger build-resultatet ud i repoets rod.

Kør build.py først. Derefter:
  python3 publicer.py

dist/katalog.json -> ../skills/, ../zip/, ../markdown/, ../til-andre-ai/,
                     ../kommunikationsskills-alle.zip,
                     ../oversigt.csv, ../kommunikationsskills-samlet.txt
                     og oversigten i ../README.md
"""
import csv, io, json, re, shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
DIST = ROOT / "dist"
SLUG = {
    "Fundament": "fundament", "Presse og medier": "presse-og-medier", "Krise": "krise",
    "Skrivning og indhold": "skrivning-og-indhold", "LinkedIn": "linkedin",
    "Strategi og analyse": "strategi-og-analyse", "Public affairs": "public-affairs",
    "Budget": "budget", "Intern og ledelse": "intern-og-ledelse",
    "Præsentationer": "praesentationer", "Rekruttering": "rekruttering",
    "Smart Brevity": "smart-brevity", "Mediemåling": "mediemaaling",
}
ORDER = list(SLUG)
FOD = "Kommunikationsskills (CC BY 4.0). Dele tilpasset fra GCS Assist (Apache 2.0)."


def main():
    kat = sorted(json.loads((DIST / "katalog.json").read_text(encoding="utf-8")), key=lambda k: k["nr"])
    n = len(kat)

    for d in ("skills", "zip", "markdown", "til-andre-ai"):
        if (REPO / d).exists():
            shutil.rmtree(REPO / d)
    shutil.copytree(DIST / "skills", REPO / "skills")
    shutil.copytree(DIST / "zip", REPO / "zip")
    shutil.copy(DIST / "kommunikationsskills-alle.zip", REPO / "kommunikationsskills-alle.zip")

    for k in kat:
        area = SLUG[k["omraade"]]
        stem = f"{k['nr']:03d}-{k['name']}"
        md = k["tekst"]
        for f, content in k["ressourcer"].items():
            md += f"\n\n---\n\n## Bilag: {f}\n\n{content}"
        for sub, fn, txt in (("markdown", stem + ".md", md), ("til-andre-ai", stem + ".txt", k["tekst_ai"])):
            p = REPO / sub / area / fn
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(txt, encoding="utf-8")

    buf = io.StringIO()
    w = csv.writer(buf, delimiter=";", lineterminator="\r\n")
    w.writerow(["Nr", "Titel", "Område", "Navn", "Beskrivelse", "Bygger på"])
    for k in kat:
        w.writerow([k["nr"], k["titel"], k["omraade"], k["name"], k["description"], k["kilde"]])
    (REPO / "oversigt.csv").write_text("﻿" + buf.getvalue(), encoding="utf-8", newline="")

    head = (
        f"KOMMUNIKATIONSSKILLS: {n} VEJLEDNINGER TIL KOMMUNIKATIONSFOLK\n\n"
        "Upload filen som viden i en custom GPT, en Gem i Gemini, en agent i Microsoft 365 Copilot eller et projekt. "
        "Når du får en opgave, så find den vejledning, hvis beskrivelse passer bedst, og følg den. "
        "Brug kun én eller få vejledninger ad gangen.\n\nINDHOLD\n"
        + "".join(f"{k['nr']:03d}  {k['titel']} ({k['omraade']})\n" for k in kat)
        + f"\n{FOD}\n"
    )
    blocks = "".join(f"\n\n{'#' * 60}\nVEJLEDNING {k['nr']:03d}\n{'#' * 60}\n\n{k['tekst_ai']}" for k in kat)
    (REPO / "kommunikationsskills-samlet.txt").write_text(head + blocks, encoding="utf-8")

    groups = {}
    for k in kat:
        groups.setdefault(k["omraade"], []).append(k)
    tabs = []
    for g in ORDER:
        if g not in groups:
            continue
        rows = "\n".join(
            f"| {k['nr']} | {k['titel']} | [zip](zip/{k['name']}.zip) · [SKILL.md](skills/{k['name']}/SKILL.md) | "
            f"[.txt](til-andre-ai/{SLUG[g]}/{k['nr']:03d}-{k['name']}.txt) |" for k in groups[g])
        tabs.append(f"### {g} ({len(groups[g])})\n\n| Nr | Skill | Claude | Andre AI |\n|---|---|---|---|\n{rows}\n")
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    readme = re.sub(r"(## Oversigt\n\n).*?(\n## Kilder)", lambda m: m.group(1) + "\n".join(tabs) + m.group(2), readme, flags=re.S)
    readme = re.sub(r"^# \d+ AI-skills", f"# {n} AI-skills", readme, flags=re.M)
    readme = re.sub(r"^\d+ færdige arbejdsmetoder", f"{n} færdige arbejdsmetoder", readme, flags=re.M)
    (REPO / "README.md").write_text(readme, encoding="utf-8")
    print(f"Publiceret: {n} skills")


if __name__ == "__main__":
    main()
