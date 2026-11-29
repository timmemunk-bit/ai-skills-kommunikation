# 217 AI-skills til kommunikationsfolk

217 færdige arbejdsmetoder på dansk til presse, krise, skrivning, strategi, intern kommunikation, Smart Brevity og mediemåling. De virker i Claude som skills og i ChatGPT, Microsoft 365 Copilot og Gemini som instruktioner.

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

I Microsoft 365 Copilot opretter du en agent og sætter teksten fra `til-andre-ai` ind under instruktioner. Feltet rummer 8.000 tegn, og alle vejledninger er under 7.000.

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

### Fundament (8)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 1 | Opsætning af projekt for kommunikationsteamet | [SKILL.md](skills/projekt-opsaetning/SKILL.md) | [.txt](til-andre-ai/fundament/001-projekt-opsaetning.txt) |
| 2 | Faktatjek af udkast | [SKILL.md](skills/faktatjek/SKILL.md) | [.txt](til-andre-ai/fundament/002-faktatjek.txt) |
| 3 | Afrensning af AI-sprog | [SKILL.md](skills/afrens-ai-sprog/SKILL.md) | [.txt](til-andre-ai/fundament/003-afrens-ai-sprog.txt) |
| 4 | AI-retningslinjer for kommunikationsteamet | [SKILL.md](skills/ai-retningslinjer/SKILL.md) | [.txt](til-andre-ai/fundament/004-ai-retningslinjer.txt) |
| 5 | Åbenhed om AI over for kunder og borgere | [SKILL.md](skills/aabenhed-om-ai/SKILL.md) | [.txt](til-andre-ai/fundament/005-aabenhed-om-ai.txt) |
| 6 | Jura i kommunikation: tjekliste | [SKILL.md](skills/jura-i-kommunikation/SKILL.md) | [.txt](til-andre-ai/fundament/006-jura-i-kommunikation.txt) |
| 7 | Tone of voice og skrivestilsguide | [SKILL.md](skills/tone-of-voice-guide/SKILL.md) | [.txt](til-andre-ai/fundament/007-tone-of-voice-guide.txt) |
| 8 | Research af et nyt emne | [SKILL.md](skills/research-af-nyt-emne/SKILL.md) | [.txt](til-andre-ai/fundament/008-research-af-nyt-emne.txt) |

### Presse og medier (32)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 9 | Morgenbrief fra medieklip | [SKILL.md](skills/morgenbrief/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/009-morgenbrief.txt) |
| 10 | Pressemeddelelse | [SKILL.md](skills/pressemeddelelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/010-pressemeddelelse.txt) |
| 11 | Pressekit og pressemateriale | [SKILL.md](skills/pressekit/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/011-pressekit.txt) |
| 12 | Journalistprofil og pitch | [SKILL.md](skills/journalist-pitch/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/012-journalist-pitch.txt) |
| 13 | Triage af pressehenvendelse og holdesvar | [SKILL.md](skills/triage-af-pressehenvendelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/013-triage-af-pressehenvendelse.txt) |
| 14 | Svar til journalister | [SKILL.md](skills/svar-til-journalist/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/014-svar-til-journalist.txt) |
| 15 | Faktaindhentning og godkendelse ved pressehenvendelser | [SKILL.md](skills/faktaindhentning-og-godkendelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/015-faktaindhentning-og-godkendelse.txt) |
| 16 | Godkendte positioner til pressen | [SKILL.md](skills/godkendte-positioner/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/016-godkendte-positioner.txt) |
| 17 | Forberedelse til interview og pressemøde | [SKILL.md](skills/interviewforberedelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/017-interviewforberedelse.txt) |
| 18 | Rettelser i medierne og spredning af fejl | [SKILL.md](skills/rettelser-og-spredning-af-fejl/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/018-rettelser-og-spredning-af-fejl.txt) |
| 19 | Berigtigelse, genmæle og Pressenævnet | [SKILL.md](skills/genmaele-og-pressenaevn/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/019-genmaele-og-pressenaevn.txt) |
| 20 | Debatforberedelse og debatcoach | [SKILL.md](skills/debatforberedelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/020-debatforberedelse.txt) |
| 21 | Paneldeltager: forbered dig selv eller din CEO | [SKILL.md](skills/paneldeltager/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/021-paneldeltager.txt) |
| 22 | Panelmoderator | [SKILL.md](skills/panelmoderator/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/022-panelmoderator.txt) |
| 23 | Influencer- og skabersamarbejde | [SKILL.md](skills/influencersamarbejde/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/023-influencersamarbejde.txt) |
| 24 | Presseliste og medierelationer | [SKILL.md](skills/presseliste-og-relationer/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/024-presseliste-og-relationer.txt) |
| 25 | Teknisk briefing | [SKILL.md](skills/teknisk-briefing/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/025-teknisk-briefing.txt) |
| 26 | Investor- og aktionærkommunikation | [SKILL.md](skills/investorkommunikation/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/026-investorkommunikation.txt) |
| 27 | Talspersoner og talspersonsmatrix | [SKILL.md](skills/talspersoner/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/027-talspersoner.txt) |
| 28 | Medieanalyse af dækningen | [SKILL.md](skills/medieanalyse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/028-medieanalyse.txt) |
| 29 | Pressevagt og håndtering af henvendelser | [SKILL.md](skills/pressevagt/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/029-pressevagt.txt) |
| 30 | Internationale medier | [SKILL.md](skills/internationale-medier/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/030-internationale-medier.txt) |
| 31 | Pressebesøg og presseture | [SKILL.md](skills/pressebesoeg/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/031-pressebesoeg.txt) |
| 32 | Interviewforløbet fra henvendelse til opfølgning | [SKILL.md](skills/interviewforloeb/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/032-interviewforloeb.txt) |
| 33 | Spørgsmålsfælder, brobygning og afbrydelser | [SKILL.md](skills/spoergsmaalsfaelder-og-brobygning/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/033-spoergsmaalsfaelder-og-brobygning.txt) |
| 34 | Gæst i en podcast | [SKILL.md](skills/gaest-i-podcast/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/034-gaest-i-podcast.txt) |
| 35 | Interview der bliver til omtale | [SKILL.md](skills/interview-der-giver-omtale/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/035-interview-der-giver-omtale.txt) |
| 36 | Medieformater: tv, radio, video og telefon | [SKILL.md](skills/medieformater/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/036-medieformater.txt) |
| 37 | Evaluering af et interview | [SKILL.md](skills/interviewevaluering/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/037-interviewevaluering.txt) |
| 38 | Fageksperter som kilder i medierne | [SKILL.md](skills/fageksperter-som-kilder/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/038-fageksperter-som-kilder.txt) |
| 39 | Ekspertkommentar til dagens nyheder | [SKILL.md](skills/ekspertkommentar-til-nyheder/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/039-ekspertkommentar-til-nyheder.txt) |
| 40 | Briefing af presse og analytikere før lancering | [SKILL.md](skills/lanceringsbriefing/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/040-lanceringsbriefing.txt) |

### Krise (34)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 41 | Kriseplan (STOP eller 14 dele) | [SKILL.md](skills/kriseplan/SKILL.md) | [.txt](til-andre-ai/krise/041-kriseplan.txt) |
| 42 | Krisescenarier og holdingstatements | [SKILL.md](skills/krisescenarier/SKILL.md) | [.txt](til-andre-ai/krise/042-krisescenarier.txt) |
| 43 | Kriseudmelding og undskyldning | [SKILL.md](skills/kriseudmelding/SKILL.md) | [.txt](til-andre-ai/krise/043-kriseudmelding.txt) |
| 44 | De første 72 timer | [SKILL.md](skills/krise-72-timer/SKILL.md) | [.txt](til-andre-ai/krise/044-krise-72-timer.txt) |
| 45 | Shitstorm: vurdering og håndtering | [SKILL.md](skills/shitstorm/SKILL.md) | [.txt](til-andre-ai/krise/045-shitstorm.txt) |
| 46 | Svarregler og kommentarer | [SKILL.md](skills/svar-paa-sociale-medier/SKILL.md) | [.txt](til-andre-ai/krise/046-svar-paa-sociale-medier.txt) |
| 47 | Genopretning efter krise | [SKILL.md](skills/genopretning-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/047-genopretning-efter-krise.txt) |
| 48 | Kriseøvelser, evaluering og træning | [SKILL.md](skills/kriseoevelse-og-traening/SKILL.md) | [.txt](til-andre-ai/krise/048-kriseoevelse-og-traening.txt) |
| 49 | Krise-FAQ og chatbotsvar | [SKILL.md](skills/krise-faq/SKILL.md) | [.txt](til-andre-ai/krise/049-krise-faq.txt) |
| 50 | Talepunkter til kundeservice og frontlinje | [SKILL.md](skills/kundeservice-under-krise/SKILL.md) | [.txt](til-andre-ai/krise/050-kundeservice-under-krise.txt) |
| 51 | Kriseorganisation og standardprocedurer | [SKILL.md](skills/kriseorganisation/SKILL.md) | [.txt](til-andre-ai/krise/051-kriseorganisation.txt) |
| 52 | Medieovervågning og tidlig varsling | [SKILL.md](skills/tidlig-varsling/SKILL.md) | [.txt](til-andre-ai/krise/052-tidlig-varsling.txt) |
| 53 | Produkttilbagekaldelse | [SKILL.md](skills/produkttilbagekaldelse/SKILL.md) | [.txt](til-andre-ai/krise/053-produkttilbagekaldelse.txt) |
| 54 | Cyberangreb og datalæk | [SKILL.md](skills/cyberangreb-og-datalaek/SKILL.md) | [.txt](til-andre-ai/krise/054-cyberangreb-og-datalaek.txt) |
| 55 | Whistleblowersag og alvorlige anklager | [SKILL.md](skills/whistleblowersag/SKILL.md) | [.txt](til-andre-ai/krise/055-whistleblowersag.txt) |
| 56 | Boykot og aktivistkampagner | [SKILL.md](skills/boykot-og-aktivisme/SKILL.md) | [.txt](til-andre-ai/krise/056-boykot-og-aktivisme.txt) |
| 57 | Ulykke, dødsfald og alvorlige hændelser | [SKILL.md](skills/ulykke-og-alvorlig-haendelse/SKILL.md) | [.txt](til-andre-ai/krise/057-ulykke-og-alvorlig-haendelse.txt) |
| 58 | Ledelses- og personsager | [SKILL.md](skills/ledelsessag/SKILL.md) | [.txt](til-andre-ai/krise/058-ledelsessag.txt) |
| 59 | Rygter og misinformation | [SKILL.md](skills/rygter-og-misinformation/SKILL.md) | [.txt](til-andre-ai/krise/059-rygter-og-misinformation.txt) |
| 60 | Risikokommunikation | [SKILL.md](skills/risikokommunikation/SKILL.md) | [.txt](til-andre-ai/krise/060-risikokommunikation.txt) |
| 61 | Beredskabsanalyse | [SKILL.md](skills/beredskabsanalyse/SKILL.md) | [.txt](til-andre-ai/krise/061-beredskabsanalyse.txt) |
| 62 | Medarbejdere under en krise | [SKILL.md](skills/medarbejdermoede-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/062-medarbejdermoede-i-krise.txt) |
| 63 | Erklæringer om ansvar og forpligtelser | [SKILL.md](skills/erklaeringer-og-forpligtelser/SKILL.md) | [.txt](til-andre-ai/krise/063-erklaeringer-og-forpligtelser.txt) |
| 64 | Allierede og tredjepartsstemmer | [SKILL.md](skills/allierede-og-tredjepartsstemmer/SKILL.md) | [.txt](til-andre-ai/krise/064-allierede-og-tredjepartsstemmer.txt) |
| 65 | Økonomiske konsekvenser af en krise | [SKILL.md](skills/oekonomiske-konsekvenser/SKILL.md) | [.txt](til-andre-ai/krise/065-oekonomiske-konsekvenser.txt) |
| 66 | Brand og markedsføring under og efter krise | [SKILL.md](skills/brand-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/066-brand-efter-krise.txt) |
| 67 | Visuel krisekommunikation | [SKILL.md](skills/visuel-krisekommunikation/SKILL.md) | [.txt](til-andre-ai/krise/067-visuel-krisekommunikation.txt) |
| 68 | Casestudie af kriser | [SKILL.md](skills/casestudie-af-kriser/SKILL.md) | [.txt](til-andre-ai/krise/068-casestudie-af-kriser.txt) |
| 69 | Teknologi og værktøjer til krisekommunikation | [SKILL.md](skills/kriseteknologi/SKILL.md) | [.txt](til-andre-ai/krise/069-kriseteknologi.txt) |
| 70 | Krise i forsyningskæden | [SKILL.md](skills/forsyningskaede-krise/SKILL.md) | [.txt](til-andre-ai/krise/070-forsyningskaede-krise.txt) |
| 71 | Læk af interne oplysninger | [SKILL.md](skills/laek-af-interne-oplysninger/SKILL.md) | [.txt](til-andre-ai/krise/071-laek-af-interne-oplysninger.txt) |
| 72 | Dialog med myndigheder under en krise | [SKILL.md](skills/myndighedsdialog-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/072-myndighedsdialog-i-krise.txt) |
| 73 | Hurtigt kriseskema til de første 15 minutter | [SKILL.md](skills/hurtigt-kriseskema/SKILL.md) | [.txt](til-andre-ai/krise/073-hurtigt-kriseskema.txt) |
| 74 | Kronologi og tidslinje | [SKILL.md](skills/kronologi/SKILL.md) | [.txt](til-andre-ai/krise/074-kronologi.txt) |

### Skrivning og indhold (38)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 75 | Kronik og debatindlæg | [SKILL.md](skills/kronik-debatindlaeg/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/075-kronik-debatindlaeg.txt) |
| 76 | Redaktørens gennemgang | [SKILL.md](skills/redaktoer-gennemgang/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/076-redaktoer-gennemgang.txt) |
| 77 | Klarsprog og stilguide | [SKILL.md](skills/klarsprog-og-stilguide/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/077-klarsprog-og-stilguide.txt) |
| 78 | Tilgængelig og inkluderende kommunikation | [SKILL.md](skills/tilgaengelig-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/078-tilgaengelig-kommunikation.txt) |
| 79 | Rubrikker og overskrifter | [SKILL.md](skills/rubrikker-og-overskrifter/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/079-rubrikker-og-overskrifter.txt) |
| 80 | Nyhedsbrev | [SKILL.md](skills/nyhedsbrev/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/080-nyhedsbrev.txt) |
| 81 | Indholdskalender og kampagne på sociale medier | [SKILL.md](skills/indholdskalender/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/081-indholdskalender.txt) |
| 82 | Opslag til Instagram, Facebook, TikTok og Bluesky | [SKILL.md](skills/opslag-til-sociale-medier/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/082-opslag-til-sociale-medier.txt) |
| 83 | SEO, GEO og AI-synlighed | [SKILL.md](skills/seo-geo/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/083-seo-geo.txt) |
| 84 | Brand kontekst dokument til GEO | [SKILL.md](skills/brand-kontekstdokument/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/084-brand-kontekstdokument.txt) |
| 85 | Flersproget og tværkulturel kommunikation | [SKILL.md](skills/tvaerkulturel-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/085-tvaerkulturel-kommunikation.txt) |
| 86 | Organisationens fortælling og Om os | [SKILL.md](skills/organisationens-fortaelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/086-organisationens-fortaelling.txt) |
| 87 | Fagartikel og blogindlæg | [SKILL.md](skills/fagartikel-og-blog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/087-fagartikel-og-blog.txt) |
| 88 | Produkt- og servicetekster | [SKILL.md](skills/produkttekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/088-produkttekster.txt) |
| 89 | Ordliste og forklaring af fagbegreber | [SKILL.md](skills/ordliste/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/089-ordliste.txt) |
| 90 | Bæredygtighedskommunikation uden greenwashing | [SKILL.md](skills/baeredygtighedskommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/090-baeredygtighedskommunikation.txt) |
| 91 | Sammenfatning og resume | [SKILL.md](skills/sammenfatning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/091-sammenfatning.txt) |
| 92 | Event og konference | [SKILL.md](skills/event-og-konference/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/092-event-og-konference.txt) |
| 93 | Podcast: koncept og episoder | [SKILL.md](skills/podcast/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/093-podcast.txt) |
| 94 | Kundecase og referencehistorie | [SKILL.md](skills/kundecase/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/094-kundecase.txt) |
| 95 | Landingsside og kampagneside | [SKILL.md](skills/landingsside/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/095-landingsside.txt) |
| 96 | Hjemmesidetekster og webstruktur | [SKILL.md](skills/hjemmesidetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/096-hjemmesidetekster.txt) |
| 97 | Videomanuskript og drejebog | [SKILL.md](skills/videomanuskript/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/097-videomanuskript.txt) |
| 98 | Billedbrief, billedvalg og billedtekster | [SKILL.md](skills/billedbrief/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/098-billedbrief.txt) |
| 99 | Tal og grafer | [SKILL.md](skills/tal-og-grafer/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/099-tal-og-grafer.txt) |
| 100 | Driftsinformation og varsling af afbrud | [SKILL.md](skills/driftsinformation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/100-driftsinformation.txt) |
| 101 | Breve med dårlige nyheder | [SKILL.md](skills/breve-med-daarlige-nyheder/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/101-breve-med-daarlige-nyheder.txt) |
| 102 | Forskningsformidling | [SKILL.md](skills/forskningsformidling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/102-forskningsformidling.txt) |
| 103 | Fondsansøgning og projektbeskrivelse | [SKILL.md](skills/fondsansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/103-fondsansoegning.txt) |
| 104 | Storytelling | [SKILL.md](skills/storytelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/104-storytelling.txt) |
| 105 | Hvidbog og rapport | [SKILL.md](skills/hvidbog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/105-hvidbog.txt) |
| 106 | Prisansøgning og indstilling | [SKILL.md](skills/prisansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/106-prisansoegning.txt) |
| 107 | FAQ og hjælpetekster | [SKILL.md](skills/faq-og-hjaelpetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/107-faq-og-hjaelpetekster.txt) |
| 108 | Mailkampagne og mailforløb | [SKILL.md](skills/mailkampagne/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/108-mailkampagne.txt) |
| 109 | Annoncetekster | [SKILL.md](skills/annoncetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/109-annoncetekster.txt) |
| 110 | Brugerskabt indhold og konkurrencer | [SKILL.md](skills/brugerskabt-indhold/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/110-brugerskabt-indhold.txt) |
| 111 | Infografik | [SKILL.md](skills/infografik/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/111-infografik.txt) |
| 112 | Skriveråd: det rette ord, skriveblokering og korrektur | [SKILL.md](skills/skriveraad/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/112-skriveraad.txt) |

### LinkedIn (7)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 113 | LinkedIn-opslag | [SKILL.md](skills/linkedin-opslag/SKILL.md) | [.txt](til-andre-ai/linkedin/113-linkedin-opslag.txt) |
| 114 | Fra noter og møder til LinkedIn-opslag | [SKILL.md](skills/fra-noter-til-opslag/SKILL.md) | [.txt](til-andre-ai/linkedin/114-fra-noter-til-opslag.txt) |
| 115 | LinkedIn-karruseller | [SKILL.md](skills/linkedin-karrusel/SKILL.md) | [.txt](til-andre-ai/linkedin/115-linkedin-karrusel.txt) |
| 116 | LinkedIn-strategi for 90 dage | [SKILL.md](skills/linkedin-strategi/SKILL.md) | [.txt](til-andre-ai/linkedin/116-linkedin-strategi.txt) |
| 117 | Analyse af LinkedIn-data | [SKILL.md](skills/linkedin-dataanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/117-linkedin-dataanalyse.txt) |
| 118 | Konkurrentanalyse på LinkedIn | [SKILL.md](skills/linkedin-konkurrentanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/118-linkedin-konkurrentanalyse.txt) |
| 119 | Opslag med graf der beviser pointen | [SKILL.md](skills/opslag-med-bevis/SKILL.md) | [.txt](til-andre-ai/linkedin/119-opslag-med-bevis.txt) |

### Strategi og analyse (30)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 120 | Kommunikationsplan efter OASIS | [SKILL.md](skills/oasis-kommunikationsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/120-oasis-kommunikationsplan.txt) |
| 121 | Adfærdsanalyse med COM-B | [SKILL.md](skills/com-b-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/121-com-b-analyse.txt) |
| 122 | Målgrupper og personas | [SKILL.md](skills/personas/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/122-personas.txt) |
| 123 | Interessentanalyse og stakeholder mapping | [SKILL.md](skills/interessentanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/123-interessentanalyse.txt) |
| 124 | Budskabshus, narrativ og budskabstest | [SKILL.md](skills/budskabshus-og-narrativ/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/124-budskabshus-og-narrativ.txt) |
| 125 | Red team af plan eller kampagne | [SKILL.md](skills/red-team/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/125-red-team.txt) |
| 126 | Effektmåling og evaluering | [SKILL.md](skills/effektmaaling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/126-effektmaaling.txt) |
| 127 | Ledelsesrapport og dashboard | [SKILL.md](skills/ledelsesrapport/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/127-ledelsesrapport.txt) |
| 128 | Spørgeskema og fokusgruppe | [SKILL.md](skills/spoergeskema-fokusgruppe/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/128-spoergeskema-fokusgruppe.txt) |
| 129 | Idéudvikling | [SKILL.md](skills/ideudvikling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/129-ideudvikling.txt) |
| 130 | Budskabstilpasning til målgruppe, kanal og medie | [SKILL.md](skills/budskabstilpasning/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/130-budskabstilpasning.txt) |
| 131 | Kampagnetoolkit til partnere | [SKILL.md](skills/kampagnetoolkit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/131-kampagnetoolkit.txt) |
| 132 | Kommunikationsaudit | [SKILL.md](skills/kommunikationsaudit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/132-kommunikationsaudit.txt) |
| 133 | Kommunikationsstrategi for organisationen | [SKILL.md](skills/kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/133-kommunikationsstrategi.txt) |
| 134 | Brandplatform | [SKILL.md](skills/brandplatform/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/134-brandplatform.txt) |
| 135 | Kreativt brief til bureau og freelancere | [SKILL.md](skills/kreativt-brief/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/135-kreativt-brief.txt) |
| 136 | Udbud, valg og styring af bureau | [SKILL.md](skills/valg-af-bureau/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/136-valg-af-bureau.txt) |
| 137 | Dialog med NGO'er og interesseorganisationer | [SKILL.md](skills/dialog-med-kritiske-organisationer/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/137-dialog-med-kritiske-organisationer.txt) |
| 138 | Medlemskommunikation | [SKILL.md](skills/medlemskommunikation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/138-medlemskommunikation.txt) |
| 139 | Nabo- og lokalsamfundskommunikation | [SKILL.md](skills/naboinformation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/139-naboinformation.txt) |
| 140 | Kommunikation om nye regler og lovkrav | [SKILL.md](skills/nye-regler-og-lovkrav/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/140-nye-regler-og-lovkrav.txt) |
| 141 | Stillingtagen i samfundsdebatten | [SKILL.md](skills/stillingtagen-i-samfundsdebat/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/141-stillingtagen-i-samfundsdebat.txt) |
| 142 | Dilemmaanalyse til ledelsen | [SKILL.md](skills/dilemmaanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/142-dilemmaanalyse.txt) |
| 143 | Kommunikation til partnere og forhandlere | [SKILL.md](skills/partnerkommunikation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/143-partnerkommunikation.txt) |
| 144 | Retorisk analyse og overbevisende argumentation | [SKILL.md](skills/retorisk-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/144-retorisk-analyse.txt) |
| 145 | Stakeholderprofiler: forstå de primære | [SKILL.md](skills/stakeholderprofil/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/145-stakeholderprofil.txt) |
| 146 | Stakeholder-handlingsplan og tracker | [SKILL.md](skills/stakeholder-handlingsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/146-stakeholder-handlingsplan.txt) |
| 147 | Workshop i stakeholder management | [SKILL.md](skills/stakeholder-workshop/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/147-stakeholder-workshop.txt) |
| 148 | Nyt navn og ny identitet | [SKILL.md](skills/nyt-navn-og-identitet/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/148-nyt-navn-og-identitet.txt) |
| 149 | Fusion og opkøb: dag 1 og de første 100 dage | [SKILL.md](skills/fusion-og-opkoeb/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/149-fusion-og-opkoeb.txt) |

### Public affairs (13)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 150 | Screening af lovforslag og regulering | [SKILL.md](skills/lovgivningsscreening/SKILL.md) | [.txt](til-andre-ai/public-affairs/150-lovgivningsscreening.txt) |
| 151 | Analyse af modpartens argumenter | [SKILL.md](skills/modpartens-argumenter/SKILL.md) | [.txt](til-andre-ai/public-affairs/151-modpartens-argumenter.txt) |
| 152 | Argumentstrategi med de 13 argumenter | [SKILL.md](skills/argumentstrategi/SKILL.md) | [.txt](til-andre-ai/public-affairs/152-argumentstrategi.txt) |
| 153 | Høringssvar og politiknotat | [SKILL.md](skills/hoeringssvar/SKILL.md) | [.txt](til-andre-ai/public-affairs/153-hoeringssvar.txt) |
| 154 | Policy brief til embedsværket | [SKILL.md](skills/policy-brief/SKILL.md) | [.txt](til-andre-ai/public-affairs/154-policy-brief.txt) |
| 155 | Udkast til ændringsforslag og lovtekst | [SKILL.md](skills/aendringsforslag/SKILL.md) | [.txt](til-andre-ai/public-affairs/155-aendringsforslag.txt) |
| 156 | Kortlægning af ordførere og partier | [SKILL.md](skills/ordfoererkortlaegning/SKILL.md) | [.txt](til-andre-ai/public-affairs/156-ordfoererkortlaegning.txt) |
| 157 | Politisk timing og det politiske vindue | [SKILL.md](skills/politisk-timing/SKILL.md) | [.txt](til-andre-ai/public-affairs/157-politisk-timing.txt) |
| 158 | Uventede allierede og koalitioner | [SKILL.md](skills/uventede-allierede/SKILL.md) | [.txt](til-andre-ai/public-affairs/158-uventede-allierede.txt) |
| 159 | Møde med politikere og interessevaretagelse | [SKILL.md](skills/politisk-moede/SKILL.md) | [.txt](til-andre-ai/public-affairs/159-politisk-moede.txt) |
| 160 | Rollespil før ministermødet | [SKILL.md](skills/rollespil-ministermoede/SKILL.md) | [.txt](til-andre-ai/public-affairs/160-rollespil-ministermoede.txt) |
| 161 | Mødelog og opfølgning i public affairs | [SKILL.md](skills/moedelog-public-affairs/SKILL.md) | [.txt](til-andre-ai/public-affairs/161-moedelog-public-affairs.txt) |
| 162 | GEO for policyindhold | [SKILL.md](skills/geo-for-policyindhold/SKILL.md) | [.txt](til-andre-ai/public-affairs/162-geo-for-policyindhold.txt) |

### Budget (5)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 163 | Årshjul, budget og ressourceplan | [SKILL.md](skills/aarshjul-og-budget/SKILL.md) | [.txt](til-andre-ai/budget/163-aarshjul-og-budget.txt) |
| 164 | Budgetoplæg der får et ja | [SKILL.md](skills/budgetoplaeg/SKILL.md) | [.txt](til-andre-ai/budget/164-budgetoplaeg.txt) |
| 165 | Budgetprioritering: skær, beskyt og invester | [SKILL.md](skills/budgetprioritering/SKILL.md) | [.txt](til-andre-ai/budget/165-budgetprioritering.txt) |
| 166 | Dokumentér AI-gevinster i budgettet | [SKILL.md](skills/ai-gevinster-i-budgettet/SKILL.md) | [.txt](til-andre-ai/budget/166-ai-gevinster-i-budgettet.txt) |
| 167 | Budgetopfølgning og afvigelser | [SKILL.md](skills/budgetopfoelgning/SKILL.md) | [.txt](til-andre-ai/budget/167-budgetopfoelgning.txt) |

### Intern og ledelse (24)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 168 | Ledertale og talepunkter | [SKILL.md](skills/ledertale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/168-ledertale.txt) |
| 169 | Synlighedsplan og kommunikationsstrategi for CEO'en | [SKILL.md](skills/synlighedsplan-for-ceo/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/169-synlighedsplan-for-ceo.txt) |
| 170 | Ledelse og organisering af kommunikationsafdelingen | [SKILL.md](skills/ledelse-af-kommunikationsafdelingen/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/170-ledelse-af-kommunikationsafdelingen.txt) |
| 171 | Medarbejderbesked og lederkit | [SKILL.md](skills/medarbejderbesked-og-lederkit/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/171-medarbejderbesked-og-lederkit.txt) |
| 172 | Town hall, all hands og stormøder | [SKILL.md](skills/stormoeder-og-all-hands/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/172-stormoeder-og-all-hands.txt) |
| 173 | Opsamling og evaluering af town hall | [SKILL.md](skills/opsamling-paa-town-hall/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/173-opsamling-paa-town-hall.txt) |
| 174 | Forandringskommunikation | [SKILL.md](skills/forandringskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/174-forandringskommunikation.txt) |
| 175 | Briefing til direktion eller minister | [SKILL.md](skills/ledelsesbriefing/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/175-ledelsesbriefing.txt) |
| 176 | Kommunikation i en politisk styret organisation | [SKILL.md](skills/politisk-styret-organisation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/176-politisk-styret-organisation.txt) |
| 177 | Workshop, træning og facilitering | [SKILL.md](skills/workshop-og-traening/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/177-workshop-og-traening.txt) |
| 178 | Retningslinjer for sociale medier | [SKILL.md](skills/sociale-medier-politik/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/178-sociale-medier-politik.txt) |
| 179 | Årsrapport og forord | [SKILL.md](skills/aarsrapport/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/179-aarsrapport.txt) |
| 180 | Interne historier og portrætter | [SKILL.md](skills/interne-historier/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/180-interne-historier.txt) |
| 181 | Præsentation og oplæg | [SKILL.md](skills/praesentation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/181-praesentation.txt) |
| 182 | Ambassadørprogram | [SKILL.md](skills/ambassadoerprogram/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/182-ambassadoerprogram.txt) |
| 183 | Strategi for intern kommunikation | [SKILL.md](skills/intern-kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/183-intern-kommunikationsstrategi.txt) |
| 184 | Onboarding og velkomst af nye medarbejdere | [SKILL.md](skills/onboarding-kommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/184-onboarding-kommunikation.txt) |
| 185 | Ledermail og ledelsesbrev | [SKILL.md](skills/ledermail/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/185-ledermail.txt) |
| 186 | Aktindsigt i kommunikationsarbejdet | [SKILL.md](skills/aktindsigt/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/186-aktindsigt.txt) |
| 187 | Undervisningsforløb i kommunikation | [SKILL.md](skills/undervisningsforloeb/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/187-undervisningsforloeb.txt) |
| 188 | Intern orientering om medieomtale | [SKILL.md](skills/intern-orientering-om-medieomtale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/188-intern-orientering-om-medieomtale.txt) |
| 189 | Kommunikation til og fra bestyrelsen | [SKILL.md](skills/bestyrelseskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/189-bestyrelseskommunikation.txt) |
| 190 | Tillidsvalgte og fagforeninger | [SKILL.md](skills/tillidsvalgte-og-fagforeninger/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/190-tillidsvalgte-og-fagforeninger.txt) |
| 191 | Dagsorden og referat | [SKILL.md](skills/dagsorden-og-referat/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/191-dagsorden-og-referat.txt) |

### Rekruttering (12)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 192 | Jobopslag og rekruttering | [SKILL.md](skills/jobopslag/SKILL.md) | [.txt](til-andre-ai/rekruttering/192-jobopslag.txt) |
| 193 | Employer branding og arbejdsgiverløfte | [SKILL.md](skills/employer-branding/SKILL.md) | [.txt](til-andre-ai/rekruttering/193-employer-branding.txt) |
| 194 | Mandat og kravprofil for en kommunikationschef | [SKILL.md](skills/mandat-og-kravprofil/SKILL.md) | [.txt](til-andre-ai/rekruttering/194-mandat-og-kravprofil.txt) |
| 195 | Kandidatbrief | [SKILL.md](skills/kandidatbrief/SKILL.md) | [.txt](til-andre-ai/rekruttering/195-kandidatbrief.txt) |
| 196 | Rekrutteringsproces for kommunikationsledere | [SKILL.md](skills/rekrutteringsproces/SKILL.md) | [.txt](til-andre-ai/rekruttering/196-rekrutteringsproces.txt) |
| 197 | Samtaleguide og vurdering af kandidater | [SKILL.md](skills/samtaleguide-og-vurdering/SKILL.md) | [.txt](til-andre-ai/rekruttering/197-samtaleguide-og-vurdering.txt) |
| 198 | Afslag og tilbagemelding til kandidater | [SKILL.md](skills/afslag-og-tilbagemelding/SKILL.md) | [.txt](til-andre-ai/rekruttering/198-afslag-og-tilbagemelding.txt) |
| 199 | De første 100 dage og måned ni | [SKILL.md](skills/de-foerste-100-dage/SKILL.md) | [.txt](til-andre-ai/rekruttering/199-de-foerste-100-dage.txt) |
| 200 | Forberedelse til jobsamtalen | [SKILL.md](skills/forberedelse-til-jobsamtalen/SKILL.md) | [.txt](til-andre-ai/rekruttering/200-forberedelse-til-jobsamtalen.txt) |
| 201 | Plan for kaffemøder når du søger job | [SKILL.md](skills/kaffemoeder-plan/SKILL.md) | [.txt](til-andre-ai/rekruttering/201-kaffemoeder-plan.txt) |
| 202 | Kaffemødet og opfølgningen | [SKILL.md](skills/kaffemoedet-og-opfoelgning/SKILL.md) | [.txt](til-andre-ai/rekruttering/202-kaffemoedet-og-opfoelgning.txt) |
| 203 | Fra kaffemøde til konsulentopgave | [SKILL.md](skills/fra-kaffemoede-til-opgave/SKILL.md) | [.txt](til-andre-ai/rekruttering/203-fra-kaffemoede-til-opgave.txt) |

### Smart Brevity (3)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 204 | Smart Brevity: format og genrer | [SKILL.md](skills/smart-brevity-grundformat/SKILL.md) | [.txt](til-andre-ai/smart-brevity/204-smart-brevity-grundformat.txt) |
| 205 | Smart Brevity: kriseopdatering | [SKILL.md](skills/smart-brevity-krisebesked/SKILL.md) | [.txt](til-andre-ai/smart-brevity/205-smart-brevity-krisebesked.txt) |
| 206 | Smart Brevity som husstil | [SKILL.md](skills/smart-brevity-husstil/SKILL.md) | [.txt](til-andre-ai/smart-brevity/206-smart-brevity-husstil.txt) |

### Mediemåling (11)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 207 | PR-KPI'er og måleramme | [SKILL.md](skills/pr-kpi-raamevaerk/SKILL.md) | [.txt](til-andre-ai/mediemaaling/207-pr-kpi-raamevaerk.txt) |
| 208 | Share of voice, prominens og spredning | [SKILL.md](skills/share-of-voice-og-prominens/SKILL.md) | [.txt](til-andre-ai/mediemaaling/208-share-of-voice-og-prominens.txt) |
| 209 | Tone, følelser og framing | [SKILL.md](skills/tone-og-framing/SKILL.md) | [.txt](til-andre-ai/mediemaaling/209-tone-og-framing.txt) |
| 210 | Budskabsgennemslag og talspersoner | [SKILL.md](skills/budskabsgennemslag/SKILL.md) | [.txt](til-andre-ai/mediemaaling/210-budskabsgennemslag.txt) |
| 211 | Temaer, dagsorden og ejerskab af emner | [SKILL.md](skills/temaer-og-dagsorden/SKILL.md) | [.txt](til-andre-ai/mediemaaling/211-temaer-og-dagsorden.txt) |
| 212 | Journalister og proaktiv presseindsats | [SKILL.md](skills/journalistanalyse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/212-journalistanalyse.txt) |
| 213 | Omdømmerisici i mediebilledet | [SKILL.md](skills/omdoemmerisici-i-medierne/SKILL.md) | [.txt](til-andre-ai/mediemaaling/213-omdoemmerisici-i-medierne.txt) |
| 214 | PR-effekt på trafik, søgning og AI-svar | [SKILL.md](skills/pr-trafik-og-soegning/SKILL.md) | [.txt](til-andre-ai/mediemaaling/214-pr-trafik-og-soegning.txt) |
| 215 | Engagement, indflydelse og tredjepartsvalidering | [SKILL.md](skills/engagement-og-indflydelse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/215-engagement-og-indflydelse.txt) |
| 216 | Narrativ hastighed og spredning | [SKILL.md](skills/narrativ-hastighed/SKILL.md) | [.txt](til-andre-ai/mediemaaling/216-narrativ-hastighed.txt) |
| 217 | Analysebrief til AI i måling | [SKILL.md](skills/analysebrief-til-maaling/SKILL.md) | [.txt](til-andre-ai/mediemaaling/217-analysebrief-til-maaling.txt) |

## Kilder og licens

Metoderne bygger på Copenhagen Review of Communications promptbiblioteker om kommunikation og krisekommunikation, på GCS Assist fra den britiske regeringskommunikation (Apache 2.0) og på inspiration fra Gudeas Complete Claude Guide for Comms. Al tekst er skrevet til biblioteket.

Udgivet under CC BY 4.0, se [LICENS.md](LICENS.md). De dele, der er tilpasset fra GCS Assist, er også under Apache 2.0, se [APACHE-2.0.txt](APACHE-2.0.txt).

Skills forbereder arbejdet. De er ikke juridisk rådgivning, og du står selv inde for det, du sender ud.
