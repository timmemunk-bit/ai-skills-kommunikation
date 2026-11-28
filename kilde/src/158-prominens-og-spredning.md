---
name: prominens-og-spredning
description: Vurderer kvaliteten af medieomtale ud fra placering og mediets autoritet, fra omtale i rubrikken over første afsnit til en bisætning i brødteksten, beregner en autoritetsvægtet effekt, og måler om dækningen er spredt på fagmedier, landsdækkende og regionale medier eller låst i én niche. Brug den, når nogen siger "prominens", "hvor fremtrædende er vi i artiklerne", "authority weighted impact", "kvalitet frem for kvantitet i medieomtalen", "dækningsspredning", "coverage diversity", "er vi låst i fagmedierne".
titel: Prominens, autoritet og dækningsspredning
omraade: Mediemåling
nr: 158
kilde: Prompt-bibliotek om strategisk medieovervågning (niveau 2: prominens og autoritetsvægtet effekt, dækningsspredning)
---

# Prominens, autoritet og dækningsspredning

Ti omtaler i en bisætning i små medier er mindre værd end én forsidehistorie i et stort medie, hvor organisationen er hovedpersonen. Prominens og autoritet gør kvaliteten synlig.

## Input
Artikler med medie, og helst rubrik, første afsnit og tekst, så placeringen kan ses.

## Trin 1: Prominens pr. omtale
- 3: organisationen er i rubrikken eller hovedpersonen.
- 2: nævnt i første afsnit eller en betydende kilde.
- 1: nævnt i brødteksten eller i en opremsning.
Skriv reglerne, og kod hver omtale.

## Trin 2: Medievægt
Lav en fast liste med medievægte, fx 3 for landsdækkende og toneangivende erhvervsmedier, 2 for regionale og vigtige fagmedier, 1 for andre. Brugeren beslutter listen. Vis den. Opfind ikke oplagstal eller læsertal.

## Trin 3: Autoritetsvægtet effekt
Pr. omtale: prominens gange medievægt. Summér pr. uge eller måned. Beregn hvor stor en andel af den samlede effekt der kommer fra topplaceringer i de tungeste medier. Vis regnestykket.

## Trin 4: Dækningsspredning
- Andel af omtalen pr. medietype og region.
- Spredningsindeks: 1 minus summen af de kvadrerede andele. Tæt på 0 betyder, at alt er i én type. Tættere på 1 betyder bred spredning. Forklar tallet i en sætning.
- Er det godt eller skidt? Det afhænger af målgrupperne. Sig det.

## Output
Konklusion, tabel med de stærkeste omtaler, udvikling over tid, spredning, og tre anbefalinger.

## Regler
- Vægte og skalaer er valg, ikke standarder. Hold dem ens over tid, ellers kan perioder ikke sammenlignes.
- Rækkevidde fra overvågningsværktøjer er potentiel, ikke faktisk læsning.

<!-- FAELLES -->
