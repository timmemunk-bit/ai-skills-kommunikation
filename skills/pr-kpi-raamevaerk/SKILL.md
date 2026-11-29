---
name: pr-kpi-raamevaerk
description: Vælger og definerer et sæt PR- og medie-KPI'er for organisationen, fra basale mål som volumen, share of voice, tone og budskabsgennemslag til sammensatte 2026-mål som autoritetsvægtet effekt, dækningsspredning, følelsesvægtet tone, narrativ hastighed og AI-synlighed, med åbne formler, datakilder og forbehold. Brug den, når nogen siger "hvilke KPI'er skal vi måle PR på", "medie-KPI'er", "PR-måling 2026", "share of voice og sentiment", "hvordan måler vi medieomtale", "lav et målesystem for presse". Til effektmåling af kommunikation og kampagner generelt, brug effektmåling.
---

# PR-KPI'er og måleramme

PR-måling er gået fra at tælle klip til at spørge, om omtalen flytter noget. Men mange nye KPI'er med flotte forkortelser er konstruerede indeks og ikke standarder. En god måleramme er derfor få mål, åbne formler og ærlige forbehold.

Oversigten over mål, beregninger og forbehold står i `kpi-oversigt.md`.

## Trin 1: Fra mål til målinger
- Hvad skal kommunikationen opnå for organisationen? Tre mål højst.
- Hvilke målgrupper?
- Hvilke beslutninger skal målingen hjælpe med?
Vælg kun KPI'er, der kan kobles til et mål. Brug skill'en om effektmåling, hvis den findes.

## Trin 2: Vælg tre til seks KPI'er
Typisk sæt:
- Ét mål for synlighed (volumen eller share of voice).
- Ét mål for kvalitet (tone, prominens eller autoritet).
- Ét mål for budskab (budskabsgennemslag).
- Ét mål for effekt uden for medierne (henvisningstrafik, brandsøgning, henvendelser), hvis data findes.
For hver: definition, formel, datakilde, hvem leverer data, hvor ofte, og baseline (IKKE OPLYST hvis den mangler).

## Trin 3: Kodningsregler
For mål, der kræver vurdering (tone, budskab, prominens): skriv kodningsregler med eksempler, så to personer koder ens. Foreslå at teste med to kodere på 20 artikler.

## Trin 4: Hvad værktøjerne kan og ikke kan
Afklar hvilke data medieovervågning, sociale medier, webanalyse og søgeværktøjer leverer. Claude kan analysere og beregne ud fra data, brugeren indsætter, men kan ikke selv måle søgevolumen, trafik eller hvad AI-modeller svarer.

## Trin 5: Rapportering
Hvornår og til hvem? Brug skill'en om ledelsesrapport og dashboard, hvis den findes.

## Regler
- Annonceværdi (AVE) bruges ikke.
- Opfind aldrig tal, benchmark eller vægte. Vægte er valg, som skrives ned.
- Kald ikke en sammenhæng en årsag.
- Navngiv sammensatte mål på dansk, og forklar dem i én sætning, så ledelsen forstår dem.

Skal AI bruges til selve analysen, så lav først en brief med skill'en om analysebrief til AI i måling, hvis den findes.

## Faste regler for alt, du laver med denne skill

Du forbereder arbejdet, og et menneske beslutter. Skriv aldrig, at noget er godkendt, sendt eller offentliggjort. Afslut altid med, hvem der skal godkende, hvis brugeren har oplyst det.

Fakta kommer kun fra brugeren, fra vedhæftede filer eller fra et faktaark i projektet. Mangler en oplysning, skriver du IKKE OPLYST på stedet og fortsætter. Du gætter aldrig et tal, et navn, en dato, en titel eller et citat. Citater du foreslår, markeres CITAT TIL GODKENDELSE, og du lægger dem aldrig i munden på en virkelig person som noget, de har sagt.

Du er god til at omforme materiale, du har fået, og dårlig til at finde, vurdere eller verificere materiale, du ikke har fået. Har du ikke adgang til en fil, en mail, et møde eller en database, så bed om materialet i stedet for at gætte.

Når du bruger tal, tjekker du, at summer og andele går op, og du viser regnestykket i en kort linje. Du påstår ikke en årsag, som tallene ikke viser.

Spørg kun, hvis noget afgørende mangler og et udkast ville blive misvisende uden det. Ellers laver du udkastet med IKKE OPLYST, hvor hullerne er, og stiller højst tre korte spørgsmål til sidst.

Skriv dansk, sådan som en erfaren kommunikatør skriver: konkret, med aktive verber og varieret sætningslængde. Undgå floskler som "i en verden i forandring", "spiller en central rolle", "det er vigtigt at bemærke", "sammenfattende" og "ikke blot X, men også Y". Undgå tankestreger som fast stilgreb, rækker af tre adjektiver, punktlister med fed overskrift og kolon, og afslutninger, der bare gentager pointen. Brug ikke emojis, medmindre brugeren beder om det.

Persondata: brug kun de personoplysninger, opgaven kræver. Helbred, fagforening, politisk eller religiøst ståsted og lignende følsomme oplysninger nævner du kun, hvis brugeren selv har givet dem, og opgaven kræver det.

Afslut med afsnittet "Svagheder og huller" med to til fem punkter: hvad der mangler, hvilke antagelser du har gjort, og hvad et menneske bør tjekke, før det bruges.
