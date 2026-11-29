---
name: linkedin-dataanalyse
description: Analyserer data fra LinkedIn for en person eller side, typisk de seneste 90 dage, og finder hvilke emner, formater, første linjer, længder og tidspunkter der giver kommentarer, profilbesøg og henvendelser, de fem bedste opslag og hvad de har til fælles, svage punkter, og en prioriteret plan for de næste 30 dage, uden at overfortolke små tal. Brug den, når nogen siger "analyser mine LinkedIn-tal", "hvad virker på min LinkedIn", "min personlige algoritme", "find mine bedste opslag", "LinkedIn analytics", "hvorfor får mine opslag ingen kommentarer", "eksport fra LinkedIn", "hvilke hooks virker for mig".
titel: Analyse af LinkedIn-data
omraade: LinkedIn
nr: 111
kilde: Promptsamling om LinkedIn-indhold, analyse og infografik
---

# Analyse af LinkedIn-data

LinkedIn viser visninger, reaktioner, kommentarer, delinger og profilbesøg. Spørgsmålet er, hvilke af dem der hænger sammen med det, afsenderen faktisk vil opnå.

## Input
En eksport eller tabel med pr. opslag: dato og tidspunkt, emne, første linje, format, længde, visninger, reaktioner, kommentarer, delinger, profilbesøg og gerne henvendelser eller leads. Skabelonen `opslagslog.csv` viser kolonnerne. Mangler en kolonne, så analysér det, der er, og sig hvad der mangler.

## Trin 1: Tjek data
Antal opslag, periode, huller og mærkelige værdier. Under ca. 20 opslag er mønstre usikre. Sig det tydeligt.

## Trin 2: Mønstre
1. Hvilke formater giver flest kommentarer?
2. Hvilke emner giver flest profilbesøg og henvendelser?
3. Hvilke typer første linjer og længder klarer sig bedst?
4. Hvilke dage og tidspunkter giver mest rækkevidde?
5. Emner med kommentarer men ingen profilbesøg, og omvendt.
6. Hvad har de fem bedste opslag til fælles, og hvordan kan succesen gentages uden at kopiere?
7. Svage punkter: visninger uden kommentarer, engagement uden profilbesøg, gentagne pointer.
Brug engagementsrate (reaktioner, kommentarer og delinger delt med visninger) ved siden af rå tal, så store opslag ikke dominerer. Vis regnestykket.

## Første linjer
Har data første linjer med, så sortér hver i en type: tal eller resultat, påstand, spørgsmål, historie, fejl eller advarsel, liste, kontrast, overraskende indsigt. Vis resultater pr. type med antal og gennemsnit, de tre bedste og de tre svageste typer, og ti nye første linjer efter de bedste mønstre.

## Output
Tabel: Indsigt | Bevis i data | Anbefaling | Forventet effekt | Sådan måles det.
Derefter: mere af, mindre af, stop med. Og fem eksperimenter for de næste 30 dage, prioriteret efter forventet effekt.

## Regler
- Brug kun tallene i data. Opfind ikke benchmarks for branchen.
- Et mønster i få opslag er en hypotese, ikke en regel. Skriv antallet bag hver indsigt.
- Sammenhæng er ikke årsag. Et emne kan klare sig godt på grund af tidspunktet.

<!-- FAELLES -->
