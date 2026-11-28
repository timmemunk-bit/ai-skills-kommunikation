# 183 AI-skills til kommunikationsfolk

183 færdige arbejdsmetoder på dansk til presse, krise, skrivning, strategi, intern kommunikation, Smart Brevity og mediemåling. De virker i Claude som skills og i ChatGPT, Microsoft 365 Copilot og Gemini som instruktioner.

Gratis og åbent. Del det videre. Vores mission er at gøre dig bedre til dit arbejde. Sharing is caring.

Ris, ros og gode idéer kan sendes til [timme@copencom.dk](mailto:timme@copencom.dk). Du kan også oprette et issue her på GitHub.

Udgivet af [Copenhagen Review of Communication](https://www.copenhagen-review-of-communication.com/).

## Hent

Den nemmeste vej er filerne under [Releases](../../releases/latest). Her ligger alle skills som zip-filer klar til Claude, plus tekstversionerne.

Du kan også klikke dig ind i mapperne:

- `skills/` har hver skill som mappe med SKILL.md og eventuelle skabeloner.
- `til-andre-ai/` har ren tekst til ChatGPT, Copilot og Gemini, sorteret efter område.
- `markdown/` har den fulde tekst med skabeloner som bilag.
- `oversigt.csv` åbner i Excel.
- `kilde/` har kildefilerne og build-scriptet, hvis du vil rette og bygge selv.

## Sådan bruger du dem

I Claude uploader du zip-filen for en skill under Customize (Tilpas) → Skills → + → Create skill → Upload a skill. Pak den ikke ud først. "Code execution and file creation" skal være slået til. Claude bruger derefter selv skill'en, når opgaven passer.

I Microsoft 365 Copilot opretter du en agent og sætter teksten fra `til-andre-ai` ind under instruktioner. Feltet rummer 8.000 tegn, og alle vejledninger er under 6.000.

I ChatGPT sætter du teksten ind som instruktioner i en custom GPT eller i et projekt.

I Gemini laver du en Gem. Bliver teksten for lang til instruktionerne, uploader du .txt-filen som viden.

Start med nr. 1, opsætning af projekt. Den laver faktaarket og godkendelseskortet, som de andre bygger på.

## Fem faste regler i alle skills

1. AI'en laver udkast. Et menneske beslutter og godkender.
2. Fakta kommer kun fra dig. Mangler noget, står der IKKE OPLYST i stedet for et gæt.
3. Tal mærkes VERIFICERET eller UVERIFICERET, og summer skal gå op.
4. Hvert svar slutter med svagheder og huller, som du bør tjekke.
5. Dansk uden AI-floskler.

## Oversigt

### Fundament (5)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 1 | Opsætning af projekt for kommunikationsteamet | [SKILL.md](skills/projekt-opsaetning/SKILL.md) | [.txt](til-andre-ai/fundament/001-projekt-opsaetning.txt) |
| 2 | Faktatjek af udkast | [SKILL.md](skills/faktatjek/SKILL.md) | [.txt](til-andre-ai/fundament/002-faktatjek.txt) |
| 3 | Afrensning af AI-sprog | [SKILL.md](skills/afrens-ai-sprog/SKILL.md) | [.txt](til-andre-ai/fundament/003-afrens-ai-sprog.txt) |
| 54 | AI-retningslinjer for kommunikationsteamet | [SKILL.md](skills/ai-retningslinjer/SKILL.md) | [.txt](til-andre-ai/fundament/054-ai-retningslinjer.txt) |
| 55 | Tone of voice og skrivestilsguide | [SKILL.md](skills/tone-of-voice-guide/SKILL.md) | [.txt](til-andre-ai/fundament/055-tone-of-voice-guide.txt) |

### Presse og medier (24)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 4 | Morgenbrief fra medieklip | [SKILL.md](skills/morgenbrief/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/004-morgenbrief.txt) |
| 5 | Pressemeddelelse | [SKILL.md](skills/pressemeddelelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/005-pressemeddelelse.txt) |
| 6 | Pressekit og pressemateriale | [SKILL.md](skills/pressekit/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/006-pressekit.txt) |
| 7 | Journalistprofil og pitch | [SKILL.md](skills/journalist-pitch/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/007-journalist-pitch.txt) |
| 8 | Svar til journalister | [SKILL.md](skills/svar-til-journalist/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/008-svar-til-journalist.txt) |
| 9 | Forberedelse til interview og pressemøde | [SKILL.md](skills/interviewforberedelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/009-interviewforberedelse.txt) |
| 10 | Berigtigelse, genmæle og Pressenævnet | [SKILL.md](skills/genmaele-og-pressenaevn/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/010-genmaele-og-pressenaevn.txt) |
| 51 | Debatforberedelse og debatcoach | [SKILL.md](skills/debatforberedelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/051-debatforberedelse.txt) |
| 62 | Influencer- og skabersamarbejde | [SKILL.md](skills/influencersamarbejde/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/062-influencersamarbejde.txt) |
| 78 | Presseliste og medierelationer | [SKILL.md](skills/presseliste-og-relationer/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/078-presseliste-og-relationer.txt) |
| 79 | Teknisk briefing | [SKILL.md](skills/teknisk-briefing/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/079-teknisk-briefing.txt) |
| 80 | Investor- og aktionærkommunikation | [SKILL.md](skills/investorkommunikation/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/080-investorkommunikation.txt) |
| 101 | Talspersoner og talspersonsmatrix | [SKILL.md](skills/talspersoner/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/101-talspersoner.txt) |
| 114 | Medieanalyse af dækningen | [SKILL.md](skills/medieanalyse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/114-medieanalyse.txt) |
| 122 | Pressevagt og håndtering af henvendelser | [SKILL.md](skills/pressevagt/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/122-pressevagt.txt) |
| 125 | Internationale medier | [SKILL.md](skills/internationale-medier/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/125-internationale-medier.txt) |
| 137 | Pressebesøg og presseture | [SKILL.md](skills/pressebesoeg/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/137-pressebesoeg.txt) |
| 167 | Interviewforløbet fra henvendelse til opfølgning | [SKILL.md](skills/interviewforloeb/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/167-interviewforloeb.txt) |
| 168 | Interviewtyper: troværdighed, positionering og krise | [SKILL.md](skills/interviewtyper/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/168-interviewtyper.txt) |
| 169 | Spørgsmålsfælder, brobygning og afbrydelser | [SKILL.md](skills/spoergsmaalsfaelder-og-brobygning/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/169-spoergsmaalsfaelder-og-brobygning.txt) |
| 170 | Gæst i en podcast | [SKILL.md](skills/gaest-i-podcast/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/170-gaest-i-podcast.txt) |
| 171 | Interview der bliver til omtale | [SKILL.md](skills/interview-der-giver-omtale/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/171-interview-der-giver-omtale.txt) |
| 172 | Medieformater: tv, radio, video og telefon | [SKILL.md](skills/medieformater/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/172-medieformater.txt) |
| 173 | Evaluering af et interview | [SKILL.md](skills/interviewevaluering/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/173-interviewevaluering.txt) |

### Krise (36)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 11 | Kriseplan (STOP eller 14 dele) | [SKILL.md](skills/kriseplan/SKILL.md) | [.txt](til-andre-ai/krise/011-kriseplan.txt) |
| 12 | Krisescenarier og holdingstatements | [SKILL.md](skills/krisescenarier/SKILL.md) | [.txt](til-andre-ai/krise/012-krisescenarier.txt) |
| 13 | Kriseudmelding og undskyldning | [SKILL.md](skills/kriseudmelding/SKILL.md) | [.txt](til-andre-ai/krise/013-kriseudmelding.txt) |
| 14 | De første 72 timer | [SKILL.md](skills/krise-72-timer/SKILL.md) | [.txt](til-andre-ai/krise/014-krise-72-timer.txt) |
| 15 | Er stormen reel? | [SKILL.md](skills/er-stormen-reel/SKILL.md) | [.txt](til-andre-ai/krise/015-er-stormen-reel.txt) |
| 16 | Svarregler og kommentarer | [SKILL.md](skills/svar-paa-sociale-medier/SKILL.md) | [.txt](til-andre-ai/krise/016-svar-paa-sociale-medier.txt) |
| 17 | Genopretning efter krise | [SKILL.md](skills/genopretning-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/017-genopretning-efter-krise.txt) |
| 18 | Kriseøvelse og evaluering | [SKILL.md](skills/kriseoevelse/SKILL.md) | [.txt](til-andre-ai/krise/018-kriseoevelse.txt) |
| 47 | Krise-FAQ og chatbotsvar | [SKILL.md](skills/krise-faq/SKILL.md) | [.txt](til-andre-ai/krise/047-krise-faq.txt) |
| 48 | Talepunkter til kundeservice og frontlinje | [SKILL.md](skills/kundeservice-under-krise/SKILL.md) | [.txt](til-andre-ai/krise/048-kundeservice-under-krise.txt) |
| 49 | Kriseorganisation og standardprocedurer | [SKILL.md](skills/kriseorganisation/SKILL.md) | [.txt](til-andre-ai/krise/049-kriseorganisation.txt) |
| 50 | Medieovervågning og tidlig varsling | [SKILL.md](skills/tidlig-varsling/SKILL.md) | [.txt](til-andre-ai/krise/050-tidlig-varsling.txt) |
| 69 | Produkttilbagekaldelse | [SKILL.md](skills/produkttilbagekaldelse/SKILL.md) | [.txt](til-andre-ai/krise/069-produkttilbagekaldelse.txt) |
| 70 | Cyberangreb og datalæk | [SKILL.md](skills/cyberangreb-og-datalaek/SKILL.md) | [.txt](til-andre-ai/krise/070-cyberangreb-og-datalaek.txt) |
| 71 | Whistleblowersag og alvorlige anklager | [SKILL.md](skills/whistleblowersag/SKILL.md) | [.txt](til-andre-ai/krise/071-whistleblowersag.txt) |
| 72 | Boykot og aktivistkampagner | [SKILL.md](skills/boykot-og-aktivisme/SKILL.md) | [.txt](til-andre-ai/krise/072-boykot-og-aktivisme.txt) |
| 73 | Ulykke, dødsfald og alvorlige hændelser | [SKILL.md](skills/ulykke-og-alvorlig-haendelse/SKILL.md) | [.txt](til-andre-ai/krise/073-ulykke-og-alvorlig-haendelse.txt) |
| 74 | Ledelses- og personsager | [SKILL.md](skills/ledelsessag/SKILL.md) | [.txt](til-andre-ai/krise/074-ledelsessag.txt) |
| 75 | Rygter og misinformation | [SKILL.md](skills/rygter-og-misinformation/SKILL.md) | [.txt](til-andre-ai/krise/075-rygter-og-misinformation.txt) |
| 76 | Risikokommunikation | [SKILL.md](skills/risikokommunikation/SKILL.md) | [.txt](til-andre-ai/krise/076-risikokommunikation.txt) |
| 77 | Beredskabsanalyse | [SKILL.md](skills/beredskabsanalyse/SKILL.md) | [.txt](til-andre-ai/krise/077-beredskabsanalyse.txt) |
| 102 | Medarbejdere under en krise | [SKILL.md](skills/medarbejdermoede-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/102-medarbejdermoede-i-krise.txt) |
| 103 | Erklæringer om ansvar og forpligtelser | [SKILL.md](skills/erklaeringer-og-forpligtelser/SKILL.md) | [.txt](til-andre-ai/krise/103-erklaeringer-og-forpligtelser.txt) |
| 104 | Allierede og tredjepartsstemmer | [SKILL.md](skills/allierede-og-tredjepartsstemmer/SKILL.md) | [.txt](til-andre-ai/krise/104-allierede-og-tredjepartsstemmer.txt) |
| 105 | Økonomiske konsekvenser af en krise | [SKILL.md](skills/oekonomiske-konsekvenser/SKILL.md) | [.txt](til-andre-ai/krise/105-oekonomiske-konsekvenser.txt) |
| 106 | Brand og markedsføring under og efter krise | [SKILL.md](skills/brand-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/106-brand-efter-krise.txt) |
| 107 | Visuel krisekommunikation | [SKILL.md](skills/visuel-krisekommunikation/SKILL.md) | [.txt](til-andre-ai/krise/107-visuel-krisekommunikation.txt) |
| 109 | Casestudie af kriser | [SKILL.md](skills/casestudie-af-kriser/SKILL.md) | [.txt](til-andre-ai/krise/109-casestudie-af-kriser.txt) |
| 110 | Teknologi og værktøjer til krisekommunikation | [SKILL.md](skills/kriseteknologi/SKILL.md) | [.txt](til-andre-ai/krise/110-kriseteknologi.txt) |
| 111 | Krise i forsyningskæden | [SKILL.md](skills/forsyningskaede-krise/SKILL.md) | [.txt](til-andre-ai/krise/111-forsyningskaede-krise.txt) |
| 112 | Læk af interne oplysninger | [SKILL.md](skills/laek-af-interne-oplysninger/SKILL.md) | [.txt](til-andre-ai/krise/112-laek-af-interne-oplysninger.txt) |
| 113 | Dialog med myndigheder under en krise | [SKILL.md](skills/myndighedsdialog-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/113-myndighedsdialog-i-krise.txt) |
| 115 | Træningsplan for kriseteamet | [SKILL.md](skills/traening-af-kriseteam/SKILL.md) | [.txt](til-andre-ai/krise/115-traening-af-kriseteam.txt) |
| 117 | Hurtigt kriseskema til de første 15 minutter | [SKILL.md](skills/hurtigt-kriseskema/SKILL.md) | [.txt](til-andre-ai/krise/117-hurtigt-kriseskema.txt) |
| 118 | Shitstorm trin for trin | [SKILL.md](skills/shitstorm-trin-for-trin/SKILL.md) | [.txt](til-andre-ai/krise/118-shitstorm-trin-for-trin.txt) |
| 135 | Kronologi og tidslinje | [SKILL.md](skills/kronologi/SKILL.md) | [.txt](til-andre-ai/krise/135-kronologi.txt) |

### Skrivning og indhold (37)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 19 | Kronik og debatindlæg | [SKILL.md](skills/kronik-debatindlaeg/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/019-kronik-debatindlaeg.txt) |
| 20 | LinkedIn for ledere og fagpersoner | [SKILL.md](skills/linkedin-for-ledere/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/020-linkedin-for-ledere.txt) |
| 21 | Redaktørens gennemgang | [SKILL.md](skills/redaktoer-gennemgang/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/021-redaktoer-gennemgang.txt) |
| 22 | Klarsprog og stilguide | [SKILL.md](skills/klarsprog-og-stilguide/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/022-klarsprog-og-stilguide.txt) |
| 23 | Tilgængelig og inkluderende kommunikation | [SKILL.md](skills/tilgaengelig-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/023-tilgaengelig-kommunikation.txt) |
| 24 | Rubrikker og overskrifter | [SKILL.md](skills/rubrikker-og-overskrifter/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/024-rubrikker-og-overskrifter.txt) |
| 25 | Nyhedsbrev | [SKILL.md](skills/nyhedsbrev/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/025-nyhedsbrev.txt) |
| 26 | Indholdskalender og kampagne på sociale medier | [SKILL.md](skills/indholdskalender/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/026-indholdskalender.txt) |
| 27 | SEO, GEO og AI-synlighed | [SKILL.md](skills/seo-geo/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/027-seo-geo.txt) |
| 52 | Flersproget og tværkulturel kommunikation | [SKILL.md](skills/tvaerkulturel-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/052-tvaerkulturel-kommunikation.txt) |
| 56 | Organisationens fortælling og Om os | [SKILL.md](skills/organisationens-fortaelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/056-organisationens-fortaelling.txt) |
| 57 | Fagartikel og blogindlæg | [SKILL.md](skills/fagartikel-og-blog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/057-fagartikel-og-blog.txt) |
| 58 | Produkt- og servicetekster | [SKILL.md](skills/produkttekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/058-produkttekster.txt) |
| 59 | Ordliste og forklaring af fagbegreber | [SKILL.md](skills/ordliste/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/059-ordliste.txt) |
| 63 | Bæredygtighedskommunikation uden greenwashing | [SKILL.md](skills/baeredygtighedskommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/063-baeredygtighedskommunikation.txt) |
| 65 | Sammenfatning og resume | [SKILL.md](skills/sammenfatning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/065-sammenfatning.txt) |
| 66 | Event og konference | [SKILL.md](skills/event-og-konference/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/066-event-og-konference.txt) |
| 67 | Podcast: koncept og episoder | [SKILL.md](skills/podcast/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/067-podcast.txt) |
| 87 | Kundecase og referencehistorie | [SKILL.md](skills/kundecase/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/087-kundecase.txt) |
| 88 | Landingsside og kampagneside | [SKILL.md](skills/landingsside/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/088-landingsside.txt) |
| 89 | Hjemmesidetekster og webstruktur | [SKILL.md](skills/hjemmesidetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/089-hjemmesidetekster.txt) |
| 90 | Videomanuskript og drejebog | [SKILL.md](skills/videomanuskript/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/090-videomanuskript.txt) |
| 91 | Billedbrief, billedvalg og billedtekster | [SKILL.md](skills/billedbrief/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/091-billedbrief.txt) |
| 92 | Tal, grafer og infografikker | [SKILL.md](skills/tal-og-grafer/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/092-tal-og-grafer.txt) |
| 93 | Driftsinformation og varsling af afbrud | [SKILL.md](skills/driftsinformation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/093-driftsinformation.txt) |
| 94 | Breve med dårlige nyheder | [SKILL.md](skills/breve-med-daarlige-nyheder/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/094-breve-med-daarlige-nyheder.txt) |
| 95 | Forskningsformidling | [SKILL.md](skills/forskningsformidling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/095-forskningsformidling.txt) |
| 99 | Fondsansøgning og projektbeskrivelse | [SKILL.md](skills/fondsansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/099-fondsansoegning.txt) |
| 126 | Storytelling | [SKILL.md](skills/storytelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/126-storytelling.txt) |
| 128 | Hvidbog og rapport | [SKILL.md](skills/hvidbog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/128-hvidbog.txt) |
| 130 | Prisansøgning og indstilling | [SKILL.md](skills/prisansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/130-prisansoegning.txt) |
| 132 | FAQ og hjælpetekster | [SKILL.md](skills/faq-og-hjaelpetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/132-faq-og-hjaelpetekster.txt) |
| 133 | Mailkampagne og mailforløb | [SKILL.md](skills/mailkampagne/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/133-mailkampagne.txt) |
| 134 | Annoncetekster | [SKILL.md](skills/annoncetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/134-annoncetekster.txt) |
| 136 | Brugerskabt indhold og konkurrencer | [SKILL.md](skills/brugerskabt-indhold/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/136-brugerskabt-indhold.txt) |
| 181 | Graf: valg og specifikation | [SKILL.md](skills/grafspecifikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/181-grafspecifikation.txt) |
| 182 | Infografik | [SKILL.md](skills/infografik/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/182-infografik.txt) |

### LinkedIn (8)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 174 | LinkedIn-opslag i elleve formater | [SKILL.md](skills/linkedin-opslagsformater/SKILL.md) | [.txt](til-andre-ai/linkedin/174-linkedin-opslagsformater.txt) |
| 175 | Fra noter og møder til LinkedIn-opslag | [SKILL.md](skills/fra-noter-til-opslag/SKILL.md) | [.txt](til-andre-ai/linkedin/175-fra-noter-til-opslag.txt) |
| 176 | LinkedIn-karruseller | [SKILL.md](skills/linkedin-karrusel/SKILL.md) | [.txt](til-andre-ai/linkedin/176-linkedin-karrusel.txt) |
| 177 | LinkedIn-strategi for 90 dage | [SKILL.md](skills/linkedin-strategi/SKILL.md) | [.txt](til-andre-ai/linkedin/177-linkedin-strategi.txt) |
| 178 | Analyse af LinkedIn-data | [SKILL.md](skills/linkedin-dataanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/178-linkedin-dataanalyse.txt) |
| 179 | Første linjer på LinkedIn | [SKILL.md](skills/foerste-linjer-paa-linkedin/SKILL.md) | [.txt](til-andre-ai/linkedin/179-foerste-linjer-paa-linkedin.txt) |
| 180 | Konkurrentanalyse på LinkedIn | [SKILL.md](skills/linkedin-konkurrentanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/180-linkedin-konkurrentanalyse.txt) |
| 183 | Opslag med graf der beviser pointen | [SKILL.md](skills/opslag-med-bevis/SKILL.md) | [.txt](til-andre-ai/linkedin/183-opslag-med-bevis.txt) |

### Strategi og analyse (27)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 28 | Kommunikationsplan efter OASIS | [SKILL.md](skills/oasis-kommunikationsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/028-oasis-kommunikationsplan.txt) |
| 29 | Adfærdsanalyse med COM-B | [SKILL.md](skills/com-b-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/029-com-b-analyse.txt) |
| 30 | Målgrupper og personas | [SKILL.md](skills/personas/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/030-personas.txt) |
| 31 | Interessentanalyse | [SKILL.md](skills/interessentanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/031-interessentanalyse.txt) |
| 32 | Budskabshus, narrativ og budskabstest | [SKILL.md](skills/budskabshus-og-narrativ/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/032-budskabshus-og-narrativ.txt) |
| 33 | Red team af plan eller kampagne | [SKILL.md](skills/red-team/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/033-red-team.txt) |
| 34 | Effektmåling og evaluering | [SKILL.md](skills/effektmaaling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/034-effektmaaling.txt) |
| 35 | Ledelsesrapport | [SKILL.md](skills/ledelsesrapport/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/035-ledelsesrapport.txt) |
| 36 | Spørgeskema og fokusgruppe | [SKILL.md](skills/spoergeskema-fokusgruppe/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/036-spoergeskema-fokusgruppe.txt) |
| 37 | Idéudvikling | [SKILL.md](skills/ideudvikling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/037-ideudvikling.txt) |
| 45 | Budskabstilpasning til målgruppe, kanal og medie | [SKILL.md](skills/budskabstilpasning/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/045-budskabstilpasning.txt) |
| 46 | Kampagnetoolkit til partnere | [SKILL.md](skills/kampagnetoolkit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/046-kampagnetoolkit.txt) |
| 81 | Kommunikationsaudit | [SKILL.md](skills/kommunikationsaudit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/081-kommunikationsaudit.txt) |
| 82 | Kommunikationsstrategi for organisationen | [SKILL.md](skills/kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/082-kommunikationsstrategi.txt) |
| 84 | Kreativt brief til bureau og freelancere | [SKILL.md](skills/kreativt-brief/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/084-kreativt-brief.txt) |
| 85 | Dialog med NGO'er og interesseorganisationer | [SKILL.md](skills/dialog-med-kritiske-organisationer/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/085-dialog-med-kritiske-organisationer.txt) |
| 86 | Møde med politikere og interessevaretagelse | [SKILL.md](skills/politisk-moede/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/086-politisk-moede.txt) |
| 100 | Nabo- og lokalsamfundskommunikation | [SKILL.md](skills/naboinformation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/100-naboinformation.txt) |
| 108 | Kommunikation om nye regler og lovkrav | [SKILL.md](skills/nye-regler-og-lovkrav/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/108-nye-regler-og-lovkrav.txt) |
| 119 | Stillingtagen i samfundsdebatten | [SKILL.md](skills/stillingtagen-i-samfundsdebat/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/119-stillingtagen-i-samfundsdebat.txt) |
| 120 | Dilemmaanalyse til ledelsen | [SKILL.md](skills/dilemmaanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/120-dilemmaanalyse.txt) |
| 127 | Kommunikation til partnere og forhandlere | [SKILL.md](skills/partnerkommunikation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/127-partnerkommunikation.txt) |
| 129 | Retorisk analyse og overbevisende argumentation | [SKILL.md](skills/retorisk-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/129-retorisk-analyse.txt) |
| 163 | Stakeholder mapping: identificér og prioritér | [SKILL.md](skills/stakeholder-identifikation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/163-stakeholder-identifikation.txt) |
| 164 | Stakeholderprofiler: forstå de primære | [SKILL.md](skills/stakeholderprofil/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/164-stakeholderprofil.txt) |
| 165 | Stakeholder-handlingsplan og tracker | [SKILL.md](skills/stakeholder-handlingsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/165-stakeholder-handlingsplan.txt) |
| 166 | Workshop i stakeholder management | [SKILL.md](skills/stakeholder-workshop/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/166-stakeholder-workshop.txt) |

### Intern og ledelse (21)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 38 | Ledertale og talepunkter | [SKILL.md](skills/ledertale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/038-ledertale.txt) |
| 39 | Medarbejderbesked og lederkit | [SKILL.md](skills/medarbejderbesked-og-lederkit/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/039-medarbejderbesked-og-lederkit.txt) |
| 40 | Forandringskommunikation | [SKILL.md](skills/forandringskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/040-forandringskommunikation.txt) |
| 41 | Briefing til direktion eller minister | [SKILL.md](skills/ledelsesbriefing/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/041-ledelsesbriefing.txt) |
| 42 | Høringssvar og politiknotat | [SKILL.md](skills/hoeringssvar/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/042-hoeringssvar.txt) |
| 43 | Workshop, træning og facilitering | [SKILL.md](skills/workshop-og-traening/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/043-workshop-og-traening.txt) |
| 44 | Jobopslag og rekruttering | [SKILL.md](skills/jobopslag/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/044-jobopslag.txt) |
| 53 | Retningslinjer for sociale medier | [SKILL.md](skills/sociale-medier-politik/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/053-sociale-medier-politik.txt) |
| 60 | Årsrapport og forord | [SKILL.md](skills/aarsrapport/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/060-aarsrapport.txt) |
| 61 | Interne historier og portrætter | [SKILL.md](skills/interne-historier/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/061-interne-historier.txt) |
| 64 | Præsentation og oplæg | [SKILL.md](skills/praesentation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/064-praesentation.txt) |
| 68 | Ambassadørprogram | [SKILL.md](skills/ambassadoerprogram/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/068-ambassadoerprogram.txt) |
| 83 | Strategi for intern kommunikation | [SKILL.md](skills/intern-kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/083-intern-kommunikationsstrategi.txt) |
| 96 | Onboarding og velkomst af nye medarbejdere | [SKILL.md](skills/onboarding-kommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/096-onboarding-kommunikation.txt) |
| 97 | Ledermail og ledelsesbrev | [SKILL.md](skills/ledermail/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/097-ledermail.txt) |
| 98 | Aktindsigt i kommunikationsarbejdet | [SKILL.md](skills/aktindsigt/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/098-aktindsigt.txt) |
| 116 | Undervisningsforløb i kommunikation | [SKILL.md](skills/undervisningsforloeb/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/116-undervisningsforloeb.txt) |
| 121 | Intern orientering om medieomtale | [SKILL.md](skills/intern-orientering-om-medieomtale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/121-intern-orientering-om-medieomtale.txt) |
| 123 | Kommunikation til og fra bestyrelsen | [SKILL.md](skills/bestyrelseskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/123-bestyrelseskommunikation.txt) |
| 124 | Tillidsvalgte og fagforeninger | [SKILL.md](skills/tillidsvalgte-og-fagforeninger/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/124-tillidsvalgte-og-fagforeninger.txt) |
| 131 | Dagsorden og referat | [SKILL.md](skills/dagsorden-og-referat/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/131-dagsorden-og-referat.txt) |

### Smart Brevity (13)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 138 | Smart Brevity: grundformat og omskrivning | [SKILL.md](skills/smart-brevity-grundformat/SKILL.md) | [.txt](til-andre-ai/smart-brevity/138-smart-brevity-grundformat.txt) |
| 139 | Smart Brevity: nyhed og artikel | [SKILL.md](skills/smart-brevity-nyhed/SKILL.md) | [.txt](til-andre-ai/smart-brevity/139-smart-brevity-nyhed.txt) |
| 140 | Smart Brevity: nyhedsbrev | [SKILL.md](skills/smart-brevity-nyhedsbrev/SKILL.md) | [.txt](til-andre-ai/smart-brevity/140-smart-brevity-nyhedsbrev.txt) |
| 141 | Smart Brevity: ledelsesopdatering | [SKILL.md](skills/smart-brevity-ledelsesopdatering/SKILL.md) | [.txt](til-andre-ai/smart-brevity/141-smart-brevity-ledelsesopdatering.txt) |
| 142 | Smart Brevity: projektstatus og beslutningsreferat | [SKILL.md](skills/smart-brevity-projektstatus/SKILL.md) | [.txt](til-andre-ai/smart-brevity/142-smart-brevity-projektstatus.txt) |
| 143 | Smart Brevity: forandringsbesked | [SKILL.md](skills/smart-brevity-forandringsbesked/SKILL.md) | [.txt](til-andre-ai/smart-brevity/143-smart-brevity-forandringsbesked.txt) |
| 144 | Smart Brevity: Slack og Teams | [SKILL.md](skills/smart-brevity-slack-teams/SKILL.md) | [.txt](til-andre-ai/smart-brevity/144-smart-brevity-slack-teams.txt) |
| 145 | Smart Brevity: mail, henvendelse og pitch | [SKILL.md](skills/smart-brevity-mail/SKILL.md) | [.txt](til-andre-ai/smart-brevity/145-smart-brevity-mail.txt) |
| 146 | Smart Brevity: LinkedIn-opslag | [SKILL.md](skills/smart-brevity-linkedin/SKILL.md) | [.txt](til-andre-ai/smart-brevity/146-smart-brevity-linkedin.txt) |
| 147 | Smart Brevity: beslutningsoplæg og briefing | [SKILL.md](skills/smart-brevity-beslutningsoplaeg/SKILL.md) | [.txt](til-andre-ai/smart-brevity/147-smart-brevity-beslutningsoplaeg.txt) |
| 148 | Smart Brevity: tale og præsentation | [SKILL.md](skills/smart-brevity-tale-og-praesentation/SKILL.md) | [.txt](til-andre-ai/smart-brevity/148-smart-brevity-tale-og-praesentation.txt) |
| 149 | Smart Brevity: kriseopdatering | [SKILL.md](skills/smart-brevity-krisebesked/SKILL.md) | [.txt](til-andre-ai/smart-brevity/149-smart-brevity-krisebesked.txt) |
| 150 | Smart Brevity som husstil | [SKILL.md](skills/smart-brevity-husstil/SKILL.md) | [.txt](til-andre-ai/smart-brevity/150-smart-brevity-husstil.txt) |

### Mediemåling (12)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 151 | PR-KPI'er og måleramme | [SKILL.md](skills/pr-kpi-raamevaerk/SKILL.md) | [.txt](til-andre-ai/mediemaaling/151-pr-kpi-raamevaerk.txt) |
| 152 | Volumen og share of voice | [SKILL.md](skills/share-of-voice/SKILL.md) | [.txt](til-andre-ai/mediemaaling/152-share-of-voice.txt) |
| 153 | Tone, følelser og framing | [SKILL.md](skills/tone-og-framing/SKILL.md) | [.txt](til-andre-ai/mediemaaling/153-tone-og-framing.txt) |
| 154 | Budskabsgennemslag og talspersoner | [SKILL.md](skills/budskabsgennemslag/SKILL.md) | [.txt](til-andre-ai/mediemaaling/154-budskabsgennemslag.txt) |
| 155 | Temaer, dagsorden og ejerskab af emner | [SKILL.md](skills/temaer-og-dagsorden/SKILL.md) | [.txt](til-andre-ai/mediemaaling/155-temaer-og-dagsorden.txt) |
| 156 | Journalister og proaktiv presseindsats | [SKILL.md](skills/journalistanalyse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/156-journalistanalyse.txt) |
| 157 | Omdømmerisici i mediebilledet | [SKILL.md](skills/omdoemmerisici-i-medierne/SKILL.md) | [.txt](til-andre-ai/mediemaaling/157-omdoemmerisici-i-medierne.txt) |
| 158 | Prominens, autoritet og dækningsspredning | [SKILL.md](skills/prominens-og-spredning/SKILL.md) | [.txt](til-andre-ai/mediemaaling/158-prominens-og-spredning.txt) |
| 159 | PR-effekt på trafik, søgning og AI-svar | [SKILL.md](skills/pr-trafik-og-soegning/SKILL.md) | [.txt](til-andre-ai/mediemaaling/159-pr-trafik-og-soegning.txt) |
| 160 | Engagement, indflydelse og tredjepartsvalidering | [SKILL.md](skills/engagement-og-indflydelse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/160-engagement-og-indflydelse.txt) |
| 161 | Narrativ hastighed og spredning | [SKILL.md](skills/narrativ-hastighed/SKILL.md) | [.txt](til-andre-ai/mediemaaling/161-narrativ-hastighed.txt) |
| 162 | PR-dashboard til ledelsen | [SKILL.md](skills/pr-dashboard/SKILL.md) | [.txt](til-andre-ai/mediemaaling/162-pr-dashboard.txt) |

## Kilder og licens

Metoderne bygger på Copenhagen Review of Communications promptbiblioteker om kommunikation og krisekommunikation, på GCS Assist fra den britiske regeringskommunikation (Apache 2.0) og på inspiration fra Gudeas Complete Claude Guide for Comms. Al tekst er skrevet til biblioteket.

Udgivet under CC BY 4.0, se [LICENS.md](LICENS.md). De dele, der er tilpasset fra GCS Assist, er også under Apache 2.0, se [APACHE-2.0.txt](APACHE-2.0.txt).

Skills forbereder arbejdet. De er ikke juridisk rådgivning, og du står selv inde for det, du sender ud.
