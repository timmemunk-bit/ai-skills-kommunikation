# Kommunikationsskills til Claude

<!-- ANTAL --> skills til kommunikationsfolk på dansk. De dækker presse, krise, skrivning, strategi og analyse, intern kommunikation og ledelse. Hver skill er en færdig arbejdsmetode, som Claude følger, når opgaven passer.

Biblioteket er gratis og åbent. Brug det, ret i det og del det videre.

## Sådan er det bygget

Alle skills følger de samme regler:

- Claude laver udkast, og et menneske beslutter og godkender.
- Fakta kommer kun fra dig, dine filer eller et faktaark. Mangler noget, skriver Claude IKKE OPLYST i stedet for at gætte.
- Tal mærkes VERIFICERET eller UVERIFICERET, og summer skal gå op.
- Hvert svar slutter med "Svagheder og huller": det, du bør tjekke, før du bruger det.
- Sproget er dansk uden de typiske AI-floskler.

Start med skill 1, opsætning af projekt. Den laver faktaarket og godkendelseskortet, som de andre skills bruger.

## To måder at bruge det på

### 1. Som rigtige skills (anbefalet)
Hver skill ligger som en zip-fil i mappen `upload-en-ad-gangen`. Upload zip-filerne en ad gangen i Claude under Customize (Tilpas) → Skills → + → Create skill → Upload a skill. Når en skill er uploadet, bruger Claude den selv, når din opgave passer til beskrivelsen. Du behøver ikke kalde den frem.

Pak ikke zip-filen ud før upload. Claude forventer en mappe med en SKILL.md indeni, og sådan er filerne pakket.

Anthropics egen vejledning: https://support.claude.com/en/articles/12512198-how-to-create-custom-skills

### 2. Som tekst til at kopiere ind
Mappen `kopier-saet-ind` har den samme tekst som almindelige markdown-filer. De virker overalt, også hvor skills ikke er slået til:

- Læg en eller flere filer ind som viden i et Claude-projekt.
- Eller sæt teksten ind som projektinstruktioner, hvis projektet kun skal én ting.
- Eller indsæt teksten først i en chat, og skriv din opgave under den.

## Oversigt

<!-- OVERSIGT -->

## Vigtigt

Skills hjælper med at forberede arbejdet. De erstatter ikke juridisk rådgivning, og du står selv inde for det, du sender ud. Flere skills nævner love, frister og regler, fx om genmæle og Pressenævnet, persondata, aktindsigt, børsregler, influencere og grøn markedsføring. Dem bør du tjekke, inden du bruger dem i en konkret sag.

Eksemplerne bruger en opdigtet virksomhed, Kystlandets Forsyning, og alle tal i dem er opdigtede.

## Kilder og tak

Metoderne bygger på tre kilder, og al tekst er skrevet til biblioteket.

- Copenhagen Review of Communications promptbiblioteker om kommunikation og krisekommunikation.
- GCS Assist fra den britiske regeringskommunikation (Government Communication Service). Promptbiblioteket er udgivet under Apache 2.0, som ligger i filen APACHE-2.0.txt. OASIS, COM-B, STOP-planen og Krebs-metoden er tilpasset fra GCS' prompts og oversat og bearbejdet til dansk.
- Complete Claude Guide for Comms fra Gudea. Den har inspireret principper som faktaarket, VERIFICERET og UVERIFICERET og hvilken rækkefølge krisens første døgn tages i.

Se LICENS.md for vilkårene.
