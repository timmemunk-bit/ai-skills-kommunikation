#!/usr/bin/env python3
"""Bygger kommunikationsskills-biblioteket.

src/NN-slug.md  -> dist/skills/slug/SKILL.md (+ evt. filer fra src/res/slug/)
                -> dist/zip/slug.zip  (mappen ligger øverst i zip, som Claude kræver)
                -> dist/kopier-saet-ind/NN-slug.md
                -> dist/katalog.json
                -> dist/kommunikationsskills-alle.zip
"""
import json, re, shutil, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC, RES, DIST = ROOT / "src", ROOT / "src" / "res", ROOT / "dist"
FAELLES = (ROOT / "faelles-regler.md").read_text(encoding="utf-8").strip()
MARK = "<!-- FAELLES -->"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def parse(path):
    txt = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", txt, re.S)
    if not m:
        sys.exit(f"{path.name}: mangler frontmatter")
    meta = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        meta[k.strip()] = v.strip()
    return meta, m.group(2).strip()


def ai_text(meta, desc, full, extra):
    """Værktøjsneutral ren tekst til ChatGPT, Copilot, Gemini m.fl."""
    def neutral(t):
        t = re.sub(r"\bClaude-projekt", "AI-projekt", t)
        t = re.sub(r"(?<!ChatGPT, )(?<!ChatGPT og )\bClaude\b(?!, Gemini)", "AI-assistenten", t)
        t = t.replace("skill'en", "vejledningen").replace("Skill'en", "Vejledningen")
        t = re.sub(r"\bskills\b", "vejledninger", t)
        t = re.sub(r"\bskill\b", "vejledning", t)
        return t
    body = neutral(full)
    body = re.sub(r"^#{1,6}\s*", "", body, flags=re.M)
    body = body.replace("**", "").replace("`", "")
    head = (
        f"{meta['titel'].upper()}\n\n"
        "Sådan bruger du teksten: Sæt den ind som instruktioner i en agent i Microsoft 365 Copilot, "
        "en custom GPT eller et projekt i ChatGPT, eller en Gem i Gemini. Du kan også uploade filen som viden "
        "eller indsætte teksten først i en chat og skrive din opgave under. Skriv opgaven med mål, kontekst, "
        "kilde og forventninger: hvad du vil have, hvorfor og til hvem, hvilket materiale der skal bruges, og "
        "længde, form og tone. Værktøjet husker ikke tidligere samtaler, og ikke alle versioner kan se dine filer "
        "og mails, så indsæt eller henvis til materialet hver gang.\n\n"
        f"Hvad den gør, og hvornår den bruges: {neutral(desc)}\n\n" + "-" * 40 + "\n\n"
    )
    txt = head + body + "\n"
    if extra:
        txt += ("\n" + "=" * 40 + "\nBILAG. Skabeloner til instruktionerne. Bliver instruktionsfeltet for langt, "
                "så upload bilagene som en separat videnfil.\n")
        for f, content in extra.items():
            txt += f"\n--- {f} ---\n" + content.replace("**", "").replace("`", "") + "\n"
    txt += "\nKilde: Kommunikationsskills (CC BY 4.0). Dele tilpasset fra GCS Assist (Apache 2.0).\n"
    return txt


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    for d in ("skills", "zip", "kopier-saet-ind"):
        (DIST / d).mkdir(parents=True)
    errors, katalog, seen = [], [], set()

    for path in sorted(SRC.glob("*.md")):
        meta, body = parse(path)
        name, desc = meta.get("name", ""), meta.get("description", "")
        for key in ("name", "description", "titel", "omraade", "nr", "kilde"):
            if not meta.get(key):
                errors.append(f"{path.name}: mangler {key}")
        if not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{path.name}: ugyldigt navn {name!r}")
        if "claude" in name or "anthropic" in name:
            errors.append(f"{path.name}: navnet må ikke indeholde claude/anthropic")
        if len(desc) > 1024:
            errors.append(f"{path.name}: description er {len(desc)} tegn (max 1024)")
        if ": " in desc or " #" in desc or desc[:1] in "'\"[{&*!|>%@`":
            errors.append(f"{path.name}: description er ikke sikker YAML (kolon+mellemrum, # eller specialtegn først)")
        if "<" in desc or ">" in desc:
            errors.append(f"{path.name}: description må ikke indeholde < eller >")
        if name in seen:
            errors.append(f"{path.name}: dublet {name}")
        seen.add(name)
        if not path.stem.endswith(name):
            errors.append(f"{path.name}: filnavn matcher ikke name")

        full = body.replace(MARK, FAELLES) if MARK in body else body + "\n\n" + FAELLES
        skill_md = f"---\nname: {name}\ndescription: {desc}\n---\n\n{full}\n"

        sdir = DIST / "skills" / name
        sdir.mkdir()
        (sdir / "SKILL.md").write_text(skill_md, encoding="utf-8")
        extra = []
        if (RES / name).is_dir():
            for f in sorted((RES / name).iterdir()):
                shutil.copy(f, sdir / f.name)
                extra.append(f.name)
        for ref in re.findall(r"`([\w\-]+\.(?:md|csv))`", full):
            if ref not in extra and ref != "SKILL.md":
                errors.append(f"{name}: henviser til {ref}, som ikke findes")

        with zipfile.ZipFile(DIST / "zip" / f"{name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(sdir.iterdir()):
                z.write(f, f"{name}/{f.name}")

        nr = int(meta["nr"])
        paste = (
            f"# {meta['titel']}\n\n"
            f"Sæt teksten herunder ind som instruktioner i et Claude-projekt, eller indsæt den "
            f"først i en chat. Den bruges, når: {desc}\n\n---\n\n{full}\n"
        )
        if extra:
            paste += "\n\nSkabeloner, som hører til (findes i zip-filen): " + ", ".join(extra) + "\n"
        (DIST / "kopier-saet-ind" / f"{nr:02d}-{name}.md").write_text(paste, encoding="utf-8")

        katalog.append({
            "nr": nr, "name": name, "titel": meta["titel"], "omraade": meta["omraade"],
            "kilde": meta["kilde"], "description": desc, "filer": extra,
            "ord": len(full.split()), "tekst": paste, "tekst_ai": ai_text(meta, desc, full, {f: (sdir / f).read_text(encoding="utf-8") for f in extra}), "skillmd": skill_md,
            "ressourcer": {f: (sdir / f).read_text(encoding="utf-8") for f in extra},
        })

    if errors:
        print("\n".join(errors))
        sys.exit(1)

    katalog.sort(key=lambda k: k["nr"])
    nrs = [k["nr"] for k in katalog]
    # Numre beholdes efter sammenlægninger, så der kan være huller. De skal bare være unikke.
    if len(set(nrs)) != len(nrs):
        sys.exit(f"Dobbelte numre: {sorted(n for n in nrs if nrs.count(n) > 1)}")
    (DIST / "katalog.json").write_text(json.dumps(katalog, ensure_ascii=False, indent=1), encoding="utf-8")

    groups = {}
    for k in katalog:
        groups.setdefault(k["omraade"], []).append(f"{k['nr']} {k['titel']}")
    order = ["Fundament", "Presse og medier", "Krise", "Skrivning og indhold", "LinkedIn", "Strategi og analyse", "Public affairs", "Budget", "Intern og ledelse", "Præsentationer", "Rekruttering", "Smart Brevity", "Mediemåling"]
    oversigt = "\n\n".join(f"{g} ({len(groups[g])}): " + ", ".join(groups[g]) for g in order if g in groups)
    tpl = ROOT / "README.md" if (ROOT / "README.md").exists() else ROOT / "README-skabelon.md"
    readme = tpl.read_text(encoding="utf-8").replace("<!-- OVERSIGT -->", oversigt).replace("<!-- ANTAL -->", str(len(katalog)))
    (DIST / "README.md").write_text(readme, encoding="utf-8")
    with zipfile.ZipFile(DIST / "kommunikationsskills-alle.zip", "w", zipfile.ZIP_DEFLATED) as z:
        z.write(DIST / "README.md", "kommunikationsskills/README.md")
        for extra in ("LICENS.md", "APACHE-2.0.txt"):
            if (ROOT / extra).exists():
                z.write(ROOT / extra, f"kommunikationsskills/{extra}")
        for k in katalog:
            z.write(DIST / "zip" / f"{k['name']}.zip", f"kommunikationsskills/upload-en-ad-gangen/{k['name']}.zip")
        for f in sorted((DIST / "kopier-saet-ind").iterdir()):
            z.write(f, f"kommunikationsskills/kopier-saet-ind/{f.name}")

    print(f"OK: {len(katalog)} skills")
    for k in katalog:
        print(f"{k['nr']:>2} {k['name']:<32} {len(k['description']):>4} tegn  {k['ord']:>5} ord  {k['omraade']}")


if __name__ == "__main__":
    main()
