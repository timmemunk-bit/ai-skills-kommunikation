---
name: faktatjek
description: Tjekker et udkast linje for linje mod et faktaark eller kildemateriale og markerer hvert tal, navn, dato og hver påstand som VERIFICERET eller UVERIFICERET uden selv at rette noget. Brug den før et udkast går til godkendelse, eller når nogen spørger "passer tallene", "faktatjek denne tekst", "kan vi stå inde for det her", "tjek pressemeddelelsen mod faktaarket", "er der noget, vi ikke kan dokumentere". Virker på pressemeddelelser, taler, opslag, rapporter, svar til journalister og alle andre tekster.
titel: Faktatjek af udkast
omraade: Fundament
nr: 2
kilde: Gudea-guiden kap. 3, gjort generel
---

# Faktatjek af udkast

Et selvsikkert udkast kan skjule et tal, ingen har tjekket. Denne skill finder dem, før godkenderen ser teksten.

## Input
- Udkastet.
- Kilden: faktaark i projektet, vedhæftet materiale eller noter fra brugeren. Er der ingen kilde, siger du det og tjekker kun intern sammenhæng (stemmer tal og datoer overens inde i teksten?).

## Fremgangsmåde
1. Træk hvert tjekbart element ud af teksten: tal, procenter, datoer, navne, titler, steder, citater og påstande om fakta ("størst", "første", "alle", "aldrig", "betroet af").
2. Sammenlign hvert element med kilden.
3. Markér:
   - VERIFICERET: står præcis sådan i kilden.
   - UVERIFICERET: står ikke i kilden, eller afviger.
   - VURDERING: en påstand, der ikke kan bevises, men kan forsvares eller fjernes (fx "vi er glade for").
4. Ved hver UVERIFICERET skriver du, hvad kilden siger, og hvad et menneske skal bekræfte. Er der en afvigelse i tal, viser du forskellen som regnestykke.
5. Tjek intern sammenhæng: samme tal skrevet forskelligt to steder, ugedag der ikke passer til datoen, summer der ikke går op.
6. Ret ikke i teksten. Du må gerne vise, hvordan en linje ville se ud med det verificerede tal, markeret som FORSLAG.

## Output
En tabel med kolonnerne Element, Står i udkastet, Kilden siger, Status og Hvad skal bekræftes. Herunder en kort optælling: antal VERIFICERET, UVERIFICERET og VURDERING, og at de tilsammen giver det samlede antal elementer.

## Hvad AI kan og ikke kan
AI kan sammenligne et udkast med de kilder, den har fået, og finde afvigelser. Den kan ikke selv afgøre, om et tal eller en påstand er sand i virkeligheden, og den kan opfinde tal med stor sikkerhed. Alt, der ikke står i kilden, er derfor UVERIFICERET, uanset hvor rigtigt det lyder.

## Særlige faldgruber
- Superlativer ("største", "førende") er næsten altid UVERIFICERET.
- Citater skal være godkendt af den, der citeres. Står det ikke i kilden, er citatet UVERIFICERET.
- Afrundinger: "over 60.000" når kilden siger 58.400 er UVERIFICERET, selv om det "lyder rigtigt".
- Datoer og ugedage: tjek dem mod hinanden, hvis året er oplyst.

## Den typiske fejl
Faktatjekket køres, efter godkenderen har set teksten, eller kun når der er tid. Kør det hver gang, før teksten sendes videre, og gem tjekket sammen med den godkendte tekst.

<!-- FAELLES -->
