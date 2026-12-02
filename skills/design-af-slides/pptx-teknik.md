# Tekniske værn, når en AI bygger PowerPoint med kode

Gælder især for biblioteket pptxgenjs, som Claudes pptx-skill bruger. Fejlene her giver korrupte filer eller filer, der ser forkerte ud hos modtageren.

## Opsætning
- Sæt layoutet før første slide. LAYOUT_16x9 er 10 x 5,625 tommer, LAYOUT_WIDE er 13,33 x 7,5 tommer.
- Hex-farver skrives med seks tegn uden #, fx "1A73E8". Brug aldrig otte tegn med gennemsigtighed.

## Objekter
- Genbrug aldrig det samme options- eller shadow-objekt på tværs af kald. Biblioteket ændrer objekterne undervejs. Lav et nyt objekt hver gang.

## Tekst og noter
- Tekstbokse uden for pladsholdere oprettes som tekstbokse.
- Talernoter lægges med slide.addNotes(), ikke som tekst på sliden.

## Grafer
- Brug native grafer med addChart() frem for billeder af grafer.
- På stablede søjlediagrammer må dataetiketternes position kun være ctr, inEnd eller inBase, aldrig outEnd.

## Kontrol
- Valider filen, før den afleveres.
- Render hver slide som billede og se efter overlap, tekst uden for kanten, kontrast og justering.
- Ret fejl og render igen.
