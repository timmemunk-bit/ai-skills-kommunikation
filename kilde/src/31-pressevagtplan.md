---
name: pressevagtplan
description: Laver en overskuelig og retfærdig vagtplan for pressevagten over en periode, med ugevagt, dagsvagt eller weekendvagt, primær vagt og backup, ferie og fravær, danske helligdage og særlige dage som juleaften, regler skrevet som tjekbare betingelser, en tabel og en opgørelse over vagtdage, weekender og helligdage pr. person, åbne vagter og konflikter vist tydeligt og en test af hvad der sker, når én melder fra. Brug den, når nogen siger "lav en vagtplan for pressevagten", "rul for pressevagt", "hvem har vagt i julen", "fordel weekendvagterne retfærdigt", "pressevagt i december", "backup på pressetelefonen".
titel: Vagtplan for pressevagten
omraade: Presse og medier
nr: 31
kilde: Prompt til pressevagtplan, job.rocks, Creating a shift schedule with ChatGPT (november 2026), tilpasset danske forhold
---

# Vagtplan for pressevagten

En vagtplan, der ser færdig ud, er ikke nødvendigvis rigtig. AI er god til at lave strukturen og dårlig til at holde styr på datoer, fravær og fordeling i hovedet. Derfor regnes planen ud og tjekkes, og huller vises i stedet for at blive skjult.

## Input
- Periode med start- og slutdato.
- Hvem der er med i rullet. Brug fornavne.
- Vagtstruktur: ugevagt, dagsvagt efter arbejdstid eller weekendvagt fra fredag kl. 16 til mandag kl. 8, og tidspunkterne.
- Kun primær vagt, eller primær og backup.
- Ferie og fravær som datoer, uden årsag.
- Helligdage og særlige dage, og om de fordeles særskilt eller følger rullet. Hvem havde jul og nytår sidst, hvis det skal med.
Uklare oplysninger som "kan måske" eller "helst ikke" spørger du ind til. Mangler noget, skriv IKKE OPLYST.

## Trin 1: Reglerne som betingelser
Skriv reglerne, så de kan tjekkes, fx:
- Ingen har vagt i deres fravær.
- Ingen har vagt to weekender i træk.
- Forskellen i antal weekender mellem den med flest og den med færrest er højst én.
- Helligdage fordeles på skift.
- Primær og backup er aldrig den samme person.
- Ved dagsvagt har ingen vagt to dage i træk.
Vis reglerne for brugeren, før planen laves. "Retfærdigt" er ikke en regel, før det er gjort målbart.

## Trin 2: Regn planen ud
- Har du et kodeværktøj, så kør `lav_vagtplan.py` med brugerens oplysninger. Det beregner danske helligdage, fordeler efter belastning, hvor weekend- og helligdage vejer tungere, og skriver tabel, fordeling og konflikter. Inputformatet står i `eksempel-input.json`.
- Uden kodeværktøj: gå dato for dato, og tæl til sidst. Skriv, at planen skal tjekkes manuelt.
- Danske helligdage: nytårsdag, skærtorsdag, langfredag, påskedag, 2. påskedag, Kristi himmelfartsdag, pinsedag, 2. pinsedag, juledag og 2. juledag. Store bededag er afskaffet fra 2024. Juleaften, nytårsaften og grundlovsdag er ikke helligdage, men mange har fri. Spørg, om de skal regnes som særlige dage.

## Trin 3: Planen
1. Tabel med uge, dato, ugedag, primær pressevagt, backup og bemærkninger, fx helligdag.
2. Opgørelse pr. person: antal vagter, vagtdage, weekender, helligdage, backupvagter og weekender i træk.
3. Vagter, ingen kan tage, står som ÅBEN. Planen fyldes aldrig ud med en, der har fravær.
4. En liste over konflikter, brudte regler og helligdage, som ingen vagt dækker.

## Trin 4: Tjek
- Gå hver regel igennem, og skriv om den holder.
- Aflysningstest: fjern én person fra én vagt, behold alt andet, og vis hullerne.
- Er fordelingen skæv, så forklar hvorfor, fx fordi fem uger skal deles af fire.

## Trin 5: Det praktiske
Til planen hører: vagttelefonens nummer, hvem der godkender uden for arbejdstid, hvornår ledelsen skal kontaktes, overdragelse ved vagtskifte med åbne sager og presselog, og hvordan man bytter vagt. Brug skill'en om pressevagt til selve proceduren. Send planen til alle, og få den bekræftet. Et svar i en chat er ikke bevis for, at nogen har sagt ja.

## Regler
- Arbejdstid, hviletid, rådighedsvagt og betaling følger overenskomst og lokale aftaler. Spørg HR, og skriv ikke regler, du ikke har fået.
- Fravær skrives uden årsag. Skriv ikke helbredsoplysninger eller andre personlige forhold ind i planen.
- Brug kun rigtige navne og fraværsdata i et AI-værktøj, organisationen har godkendt til persondata.
- Et menneske godkender planen. Ved mange løbende ændringer er et vagtplanssystem bedre end en chat.

<!-- FAELLES -->
