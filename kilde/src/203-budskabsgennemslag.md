---
name: budskabsgennemslag
description: Måler om organisationens kernebudskaber kommer igennem i medierne, også når ordene er andre, med budskabsmatch på meningen og ikke kun ordene, budskabstæthed pr. artikel, eksempler på hvor det lykkedes og ikke lykkedes, hvilke talspersoner der citeres om hvad, og forskelle mellem fagmedier og dagblade. Brug den, når nogen siger "kom vores budskaber igennem", "budskabspenetration", "message penetration", "måler vi vores kernebudskaber", "hvem citeres af vores talspersoner", "semantisk budskabsmatch".
titel: Budskabsgennemslag og talspersoner
omraade: Mediemåling
nr: 203
kilde: Prompt-bibliotek om strategisk medieovervågning (niveau 1: budskabspenetration, niveau 2: semantisk budskabsmatch og budskabstæthed)
---

# Budskabsgennemslag og talspersoner

At et budskab kom igennem, betyder ikke, at journalisten brugte vores ord. Det betyder, at læseren fik vores pointe. Derfor måles meningen, ikke kun ordene.

## Input
De tre til fem kernebudskaber, gerne med eksempler på formuleringer, der tæller som delvist, artikeltekster, og listen over talspersoner.

## Trin 1: Definér budskaberne
For hvert budskab: kernen i én sætning, ord og formuleringer, der tæller som tydeligt, og eksempler på, hvad der tæller som delvist. Fx kan "sikker deling af data mellem systemer" tælle for et budskab om "zero trust".

## Trin 2: Kod artiklerne
For hver artikel og hvert budskab: 0 ikke til stede, 1 delvist, 2 tydeligt. Notér også, om budskabet kom fra vores citat eller fra journalistens egen tekst, og om det blev gengivet kritisk.

## Trin 3: Beregn
- Budskabsgennemslag: andel artikler med mindst ét budskab på niveau 1 eller 2.
- Budskabsmatch: gennemsnitlig score pr. budskab.
- Budskabstæthed: antal budskaber fundet divideret med antal artikler.
- Fordeling på medietyper: fagmedier, dagblade, lokale, online.
Vis regnestykkerne.

## Trin 4: Talspersoner
Hvem citeres, hvor ofte, om hvad, og stemmer det med strategien og talspersonsmatricen? Brug skill'en om talspersoner, hvis den findes.

## Output
- Konklusion i tre linjer.
- Tabel pr. budskab og medietype.
- To eksempler, hvor budskabet kom igennem, og to, hvor det ikke gjorde, med kort citat og forklaring.
- Tre anbefalinger: hvilke budskaber skal skærpes, bevises bedre eller droppes?

## Regler
- Kodningen er en vurdering. Markér den VURDERING og beskriv reglerne.
- Et budskab, der citeres for at blive kritiseret, tæller ikke som gennemslag.

<!-- FAELLES -->
