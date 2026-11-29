---
name: tal-og-grafer
description: Gør tal, statistik og data forståelige i kommunikation, fra valg af de vigtigste tal og sammenligninger der giver mening, over tekst der forklarer hvad tallene betyder og ikke betyder, til valg af graftype og en præcis grafspecifikation med akser, sortering, farver, fremhævning, titel, kilde og format til LinkedIn, slide eller rapport, som en designer, Excel eller et AI-værktøj kan lave grafen efter. Brug den, når nogen siger "hvordan formidler vi tallene", "hvilken graf skal vi bruge", "lav en graf til LinkedIn", "datahistorie", "gør statistikken forståelig", "tallene skal i pressemeddelelsen", "søjlediagram", "sammenlign to perioder", "graf i 1080x1080".
titel: Tal og grafer
omraade: Skrivning og indhold
nr: 100
kilde: CRC-promptbiblioteket (mediekit), Gudea-guiden (tal med mening), promptsamling om grafer og infografik
---

# Tal og grafer

Et tal bliver først til kommunikation, når modtageren kan se, om det er meget eller lidt, og hvad det betyder. En graf skal vise én pointe ærligt. Til infografikker, se skill'en om infografik. Til dashboards, se skill'en om ledelsesrapport og dashboard.

## Input
Data som tabel eller CSV, kilde og periode, budskabet i én sætning hvis det findes, hvem der skal forstå tallene, og hvor de skal bruges.

## Trin 1: Find historien
- Den vigtigste pointe i én sætning, og de tre tal der bærer den.
- Sammenlign med tid (før og nu), andre (gennemsnit, andre steder) eller mål.
- Hvad kan tallene ikke vise? Fx sammenhæng frem for årsag, usikkerhed, små grupper.
- Tjek at summer, procenter og perioder går op. Vis regnestykkerne. Stemmer budskabet ikke med data, så sig det før noget andet.

## Trin 2: Formuler tallene
- Afrund, så de kan huskes, men sig at de er afrundede.
- Gør store tal håndgribelige, fx "hver tiende" frem for "10,2 procent", hvis præcisionen ikke betyder noget.
- Procent og procentpoint er ikke det samme.
- Angiv altid kilde og periode.

## Trin 3: Vælg graf
- Sammenligning af kategorier: liggende søjler, sorteret.
- Udvikling over tid: linje.
- Andele: stablet søjle eller donut med tre til seks dele. Små dele samles i "Øvrige". Lagkage kun med to til tre dele.
- To perioder: søjler side om side med procentvis ændring, eller en hældningsgraf.
- Fordeling: histogram eller punktdiagram. Proces: tragt eller flow. Hierarki: treemap.
- Ét vigtigt tal: stort tal med forklaring.
Anbefal én type med begrundelse og nævn op til to alternativer.

## Trin 4: Specifikation
Graftype, akser med enheder (Y-aksen starter i nul ved søjler), hvilke data der vises og udelades, sortering, højst fem farver med én fremhævningsfarve, titel der siger pointen, undertitel, etiketter kun hvor de hjælper, kilde og periode, format (1080x1080, 1080x1350, 1200x627, 16:9 eller A4), én nøgleindsigt under grafen og alt-tekst med de vigtigste tal. Skal grafen laves med et AI-værktøj eller i kode, så skriv også instruktionen eller koden.

## Regler
- Brug kun de tal, brugeren har givet. Opfind aldrig data, mål eller sammenligningstal.
- Vælg ikke kun de tal, der passer til budskabet. Sig det, hvis vigtige tal peger den anden vej.
- Ingen 3D, skygger eller afskårne akser, der overdriver forskelle.
- Når grafen er lavet, tjekker et menneske hvert tal mod data, før den udgives.

<!-- FAELLES -->
