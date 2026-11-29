---
name: budgetopfoelgning
description: Følger kommunikationsbudgettet op måned for måned, med forbrug mod budget pr. post, afvigelser og forklaringer, prognose for resten af året, graf over forbruget, og scenarier hvis indtægter eller bevillinger falder, så kommunikationschefen kan svare økonomi før de spørger og flytte penge i tide. Brug den, når nogen siger "budgetopfølgning", "forbrug mod budget", "afvigelser i budgettet", "prognose for kommunikationsbudgettet", "hvor langt er vi i budgettet", "hvad hvis vi får 10 procent mindre", "månedlig budgetstatus".
titel: Budgetopfølgning og afvigelser
omraade: Budget
nr: 149
kilde: OpenAI Academy, prompt pack for analysts in government (budget og finansiel analyse), udbygget
---

# Budgetopfølgning og afvigelser

Et budget, der kun ses på i december, kan ikke styres. En kort månedlig opfølgning viser, hvor pengene går hen, og giver tid til at flytte dem, før det er for sent.

## Input
Budget pr. post og måned, faktisk forbrug til dato, kendte forpligtelser (kontrakter, bestillinger), og planlagte aktiviteter resten af året. Se skemaet i `budgetopfoelgning.csv`.

## Trin 1: Afvigelser
Pr. post: budget til dato, forbrug til dato, afvigelse i kroner og procent. Markér afvigelser over en grænse, brugeren vælger, fx 10 procent. Kontrollér at summerne går op, og vis regnestykket.

## Trin 2: Forklaringer
For hver markeret afvigelse: årsag (tidsforskydning, pris, nyt behov, krise, besparelse), om den er midlertidig eller varig, og hvad der gøres. Kun forklaringer, brugeren giver eller data viser. Ellers IKKE OPLYST.

## Trin 3: Prognose
Forventet forbrug ved årets udgang pr. post ud fra forbrug, forpligtelser og planer. Hvor ender I over eller under, og hvad kan flyttes?

## Trin 4: Scenarier
Hvis bevillingen eller indtægterne falder, fx 10 procent: hvilke poster påvirkes, hvad betyder det for leverancerne, og hvilke muligheder er der for at afbøde. Til prioritering, brug skill'en om skær, beskyt og invester.

## Output
Tabel med afvigelser, en graf over forbrug mod budget over året (brug skill'en om tal og grafer), prognosen, og en status på fem linjer til ledelsen eller økonomi.

## Regler
- Kun tal fra brugerens data. Gæt aldrig.
- Skil tydeligt mellem faktisk forbrug, forpligtelser og prognose.
- Resultatet er et udkast. Økonomifunktionen tjekker tallene, før de bruges.

<!-- FAELLES -->
