---
name: share-of-voice-og-prominens
description: Analyserer hvor meget og hvor godt organisationen er dækket i medierne over en periode, med volumen pr. medie og medietype, dækningsbølger og hvad der udløste dem, share of voice mod de nærmeste konkurrenter, prominens fra rubrik til bisætning, en autoritetsvægtet effekt og om dækningen er spredt eller låst i én niche, ud fra data fra medieovervågning. Brug den, når nogen siger "share of voice", "hvor meget fylder vi i medierne", "sammenlign os med konkurrenterne", "dækningsbølger", "prominens", "authority weighted impact", "kvalitet frem for kvantitet i medieomtalen", "dækningsspredning", "er vi låst i fagmedierne".
titel: Share of voice, prominens og spredning
omraade: Mediemåling
nr: 191
kilde: Prompt-bibliotek om strategisk medieovervågning (niveau 1 volumen og synlighed, niveau 2 prominens og dækningsspredning)
---

# Share of voice, prominens og spredning

Share of voice viser, hvor stor en del af samtalen organisationen står for. Prominens viser, om den er hovedperson eller bisætning. Ti omtaler i en opremsning i små medier er mindre værd end én forsidehistorie, hvor organisationen er i rubrikken. Ingen af delene siger, om omtalen er god. Til tone, se skill'en om tone og framing.

## Input
Eksport fra medieovervågning for organisationen og de udvalgte konkurrenter, med medie, dato, overskrift og helst rubrik, første afsnit og tekst. Samme søgekriterier og periode for alle. Er de forskellige, så sig det, for så kan tallene ikke sammenlignes.

## Del 1: Omfang og share of voice
1. Volumen pr. uge eller måned, pr. medie og medietype. Tjek at summerne giver totalen.
2. Dækningsbølger: toppene og hvad der udløste dem (eget udspil, sag, branchenyhed, sæson). Kun ud fra artiklerne.
3. Artikler med mest efterfølgende omtale, og hvad de havde til fælles.
4. Share of voice: egne omtaler delt med summen for alle udvalgte aktører, i procent pr. periode og medietype. Vis regnestykket.
5. Hvor vi fylder mere eller mindre end konkurrenterne, og branchehistorier der dækkes uden os.

## Del 2: Prominens og autoritet
Kod hver omtale efter skalaen i `prominens-skala.md`: 3 i rubrikken eller hovedperson, 2 i første afsnit eller betydende kilde, 1 i brødteksten. Gang med en medievægt fra en liste, brugeren beslutter. Summér pr. periode, og vis hvor stor en andel der kommer fra topplaceringer i de tungeste medier.

## Del 3: Spredning
Andel pr. medietype og region. Spredningsindeks: 1 minus summen af de kvadrerede andele. Tæt på 0 betyder, at alt er i én type. Tæt på 1 betyder bred spredning. Om det er godt eller skidt, afhænger af målgrupperne. Sig det.

## Output
Konklusion i tre linjer, tabel med volumen og share of voice, de stærkeste omtaler, udvikling over tid, spredning og tre anbefalinger. Forslag til grafer: linje for volumen, liggende søjler for share of voice. Se skill'en om tal og grafer.

## Regler
- Share of voice afhænger helt af søgekriterierne og hvilke konkurrenter der er med. Skriv kriterierne.
- Vægte og skalaer er valg, ikke standarder. Hold dem ens over tid.
- Rækkevidde fra overvågningsværktøjer er potentiel, ikke faktisk læsning. Opfind ikke oplagstal, læsertal eller årsager til toppe.

<!-- FAELLES -->
