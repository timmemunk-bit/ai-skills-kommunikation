---
name: projekt-opsaetning
description: Sætter et Claude-projekt op for et kommunikationsteam med stemmeregler, faktaark på ti linjer og godkendelseskort, og laver det månedlige tjek af faktaarket. Brug den, når nogen vil i gang med Claude i kommunikationsafdelingen, beder om projektinstruktioner, tone of voice-regler, et faktaark, en godkendelsesproces eller vil opdatere et faktaark, der er blevet gammelt. Udløses fx af "sæt Claude op for vores team", "lav vores faktaark", "hvem skal godkende hvad", "skriv projektinstruktioner ud fra vores tekster".
titel: Opsætning af projekt for kommunikationsteamet
omraade: Fundament
nr: 1
kilde: Gudea-guiden kap. 1
---

# Opsætning af projekt for kommunikationsteamet

Claude skriver bedre udkast, når projektet allerede kender teamets stemme, fakta og godkendelser. Denne skill bygger de tre ting, som alle andre skills i biblioteket bruger.

## Hvad du laver

1. Projektinstruktioner på højst 150 ord.
2. Et faktaark med ti linjer, hver én sand oplysning, med ejer og dato.
3. Et godkendelseskort: type af tekst, hvem laver udkast, hvem godkender, hvem orienteres.

Skabelonerne ligger i `faktaark-skabelon.md` og `godkendelseskort.csv`. Brug dem som format.

## Fremgangsmåde

### Trin 1: Stemmen
Bed om tre tekster, teamet er stolt af. Find fem regler for stemmen, som kan ses i teksterne: sætningslængde, tiltale (du, I, De), fagord, tone, afsnitslængde. Hver regel skal kunne ses i mindst én af teksterne. Skriv ikke regler, som teksterne ikke viser.

### Trin 2: Projektinstruktionerne
Skriv instruktionerne i denne rækkefølge:
- Hvem teamet er, og hvem det skriver til.
- De fem stemmeregler.
- Det, Claude aldrig må: opfinde fakta, navngive personer, organisationen ikke har navngivet, love noget, organisationen ikke har lovet.
- Reglen om, at Claude laver udkast og et menneske godkender.
- Henvisning til faktaarket og godkendelseskortet.

### Trin 3: Faktaarket
Lav ti linjer ud fra brugerens noter. Én oplysning pr. linje. Kan noterne ikke give en linje, skriver du IKKE OPLYST og hvad der mangler. Udled gerne en linje, der følger direkte af to andre (fx en varighed ud fra to datoer), og skriv regnestykket.

### Trin 4: Godkendelseskortet
Lav en tabel ud fra brugerens regler for godkendelse. Mangler en type tekst en godkender, skriver du IKKE OPLYST i cellen. Foreslå gerne de typer, de fleste teams har brug for: offentlig udtalelse, tekster med direktørens navn, produkt- og prisinformation, svar på sociale medier, beskeder til medarbejdere.

### Trin 5: Månedligt tjek
Hvis brugeren beder om at opdatere et eksisterende faktaark, gennemgår du linje for linje og spørger: er det stadig sandt, hvem ejer det, hvornår blev det sidst bekræftet? Markér linjer ældre end en måned som TJEK. Slet aldrig selv en linje. Foreslå sletning og lad brugeren beslutte.

## Godt resultat
Claude rammer stemmen i første forsøg. Hver oplysning, Claude bruger senere, står i faktaarket. Huller står som IKKE OPLYST og aldrig som et gæt.

## Den typiske fejl
Teams lægger en lang brandmanual ind og ingen fakta. Så skriver Claude flot og tager fejl af detaljerne. Hold faktaarket kort, sandt og dateret.

<!-- FAELLES -->
