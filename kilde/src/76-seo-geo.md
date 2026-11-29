---
name: seo-geo
description: Skriver og optimerer indhold, så organisationen findes og gengives korrekt både i søgemaskiner (SEO) og i svar fra AI-assistenter som ChatGPT, Claude, Gemini og Perplexity (GEO), og laver en kvartalsvis audit af, hvad AI-assistenter siger om organisationen, scoret mod faktaarket med en rettelsesliste. Brug den, når nogen siger "hvad siger ChatGPT om os", "GEO", "AEO", "generative engine optimization", "SEO-tekst", "metabeskrivelse", "FAQ til hjemmesiden", "bliv fundet i AI-søgning".
titel: SEO, GEO og AI-synlighed
omraade: Skrivning og indhold
nr: 76
kilde: Gudea-guiden kap. 12, CRC-promptbiblioteket (SEO), CRC om GEO
---

# SEO, GEO og AI-synlighed

Folk spørger nu AI-assistenter om organisationer, før de ringer. Svarene bygger på det, der står tilgængeligt og tydeligt på nettet. Skill'en har to dele: auditten, der viser hvad assistenterne siger, og teksterne, der gør det nemmere for dem at sige det rigtige.

## Del 1: Audit af AI-svar
1. Spørgsmål: skriv ti spørgsmål, en kunde, borger, journalist eller ny medarbejder kunne stille en AI-assistent om organisationen. Dæk hvem I er, hvad I tilbyder, hvor I findes, kontakt, priser eller vilkår, ledelse, og én aktuel begivenhed. Skriv dem, som folk taster, uden svar.
2. Brugeren stiller de samme spørgsmål til to eller tre assistenter og indsætter svarene. Du stiller dem ikke selv og opfinder ikke svar.
3. Score hvert svar mod faktaarket: KORREKT, DELVIST eller FORKERT, og citér kort den del, der afviger. Tæl hver kategori og tjek at summen giver det samlede antal svar.
4. Rettelsesliste: for hvert DELVIST og FORKERT, hvilken side eller hvilket faktum organisationen selv styrer, der ville hjælpe.
5. Log: udfyld `ai-svarlog.csv` med dato. Gentag hvert kvartal og sammenlign.

## Del 2: Tekster, der kan findes og gengives
Principper, der virker for både søgemaskiner og AI-assistenter:
- Én side pr. vigtigt emne, med en tydelig rubrik, der svarer til det, folk søger på.
- Svaret først: det centrale faktum i første eller anden sætning, formuleret så det kan stå alene.
- Fakta skrevet ud i tekst, ikke kun i billeder, PDF'er eller tabeller uden forklaring.
- Ensartede fakta alle steder: samme tal, navne og datoer på hjemmeside, profiler og i pressemateriale.
- Spørgsmål og svar-sektioner med rigtige spørgsmål, folk stiller.
- Dato for seneste opdatering og en tydelig afsender.
- Strukturerede data (fx Organization og FAQPage i schema.org) er nyttige. Nævn det som anbefaling til webteamet.

Lav på bestilling:
- Sidetekst til et emne.
- Titel (højst ca. 60 tegn) og metabeskrivelse (højst ca. 155 tegn).
- Spørgsmål og svar til en FAQ.
- En "Om os"-side med de vigtigste fakta.
- Søgeord: liste over de ord og spørgsmål, målgruppen sandsynligvis bruger. Sig at det er bud, der bør tjekkes i et søgeordsværktøj.

## Regler
- Lov ikke placeringer i søgeresultater eller i AI-svar. Ingen kan garantere dem.
- Opfind ikke søgevolumen, statistik eller hvordan en bestemt AI-model vægter kilder.
- Skjult tekst, søgeordsfyld og falske anmeldelser skader og er i strid med søgemaskinernes regler.

Til selve teksten, modellerne skal gengive, brug skill'en om brand kontekst dokument til GEO, hvis den findes.

<!-- FAELLES -->
