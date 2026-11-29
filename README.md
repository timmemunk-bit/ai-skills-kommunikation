# 214 AI-skills til kommunikationsfolk

214 færdige arbejdsmetoder på dansk til presse, krise, skrivning, strategi, intern kommunikation, Smart Brevity og mediemåling. De virker i Claude som skills og i ChatGPT, Microsoft 365 Copilot og Gemini som instruktioner.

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

### Presse og medier (29)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 9 | Morgenbrief fra medieklip | [SKILL.md](skills/morgenbrief/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/009-morgenbrief.txt) |
| 10 | Pressemeddelelse | [SKILL.md](skills/pressemeddelelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/010-pressemeddelelse.txt) |
| 11 | Pressekit og pressemateriale | [SKILL.md](skills/pressekit/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/011-pressekit.txt) |
| 12 | Journalistprofil og pitch | [SKILL.md](skills/journalist-pitch/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/012-journalist-pitch.txt) |
| 13 | Svar til journalister | [SKILL.md](skills/svar-til-journalist/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/013-svar-til-journalist.txt) |
| 14 | Forberedelse til interview og pressemøde | [SKILL.md](skills/interviewforberedelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/014-interviewforberedelse.txt) |
| 15 | Rettelser i medierne og spredning af fejl | [SKILL.md](skills/rettelser-og-spredning-af-fejl/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/015-rettelser-og-spredning-af-fejl.txt) |
| 16 | Berigtigelse, genmæle og Pressenævnet | [SKILL.md](skills/genmaele-og-pressenaevn/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/016-genmaele-og-pressenaevn.txt) |
| 17 | Debatforberedelse og debatcoach | [SKILL.md](skills/debatforberedelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/017-debatforberedelse.txt) |
| 18 | Paneldeltager: forbered dig selv eller din CEO | [SKILL.md](skills/paneldeltager/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/018-paneldeltager.txt) |
| 19 | Panelmoderator | [SKILL.md](skills/panelmoderator/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/019-panelmoderator.txt) |
| 20 | Influencer- og skabersamarbejde | [SKILL.md](skills/influencersamarbejde/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/020-influencersamarbejde.txt) |
| 21 | Presseliste og medierelationer | [SKILL.md](skills/presseliste-og-relationer/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/021-presseliste-og-relationer.txt) |
| 22 | Teknisk briefing | [SKILL.md](skills/teknisk-briefing/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/022-teknisk-briefing.txt) |
| 23 | Investor- og aktionærkommunikation | [SKILL.md](skills/investorkommunikation/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/023-investorkommunikation.txt) |
| 24 | Talspersoner og talspersonsmatrix | [SKILL.md](skills/talspersoner/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/024-talspersoner.txt) |
| 25 | Medieanalyse af dækningen | [SKILL.md](skills/medieanalyse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/025-medieanalyse.txt) |
| 26 | Pressevagt og håndtering af henvendelser | [SKILL.md](skills/pressevagt/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/026-pressevagt.txt) |
| 27 | Internationale medier | [SKILL.md](skills/internationale-medier/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/027-internationale-medier.txt) |
| 28 | Pressebesøg og presseture | [SKILL.md](skills/pressebesoeg/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/028-pressebesoeg.txt) |
| 29 | Interviewforløbet fra henvendelse til opfølgning | [SKILL.md](skills/interviewforloeb/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/029-interviewforloeb.txt) |
| 30 | Spørgsmålsfælder, brobygning og afbrydelser | [SKILL.md](skills/spoergsmaalsfaelder-og-brobygning/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/030-spoergsmaalsfaelder-og-brobygning.txt) |
| 31 | Gæst i en podcast | [SKILL.md](skills/gaest-i-podcast/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/031-gaest-i-podcast.txt) |
| 32 | Interview der bliver til omtale | [SKILL.md](skills/interview-der-giver-omtale/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/032-interview-der-giver-omtale.txt) |
| 33 | Medieformater: tv, radio, video og telefon | [SKILL.md](skills/medieformater/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/033-medieformater.txt) |
| 34 | Evaluering af et interview | [SKILL.md](skills/interviewevaluering/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/034-interviewevaluering.txt) |
| 35 | Fageksperter som kilder i medierne | [SKILL.md](skills/fageksperter-som-kilder/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/035-fageksperter-som-kilder.txt) |
| 36 | Ekspertkommentar til dagens nyheder | [SKILL.md](skills/ekspertkommentar-til-nyheder/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/036-ekspertkommentar-til-nyheder.txt) |
| 37 | Briefing af presse og analytikere før lancering | [SKILL.md](skills/lanceringsbriefing/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/037-lanceringsbriefing.txt) |

### Krise (34)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 38 | Kriseplan (STOP eller 14 dele) | [SKILL.md](skills/kriseplan/SKILL.md) | [.txt](til-andre-ai/krise/038-kriseplan.txt) |
| 39 | Krisescenarier og holdingstatements | [SKILL.md](skills/krisescenarier/SKILL.md) | [.txt](til-andre-ai/krise/039-krisescenarier.txt) |
| 40 | Kriseudmelding og undskyldning | [SKILL.md](skills/kriseudmelding/SKILL.md) | [.txt](til-andre-ai/krise/040-kriseudmelding.txt) |
| 41 | De første 72 timer | [SKILL.md](skills/krise-72-timer/SKILL.md) | [.txt](til-andre-ai/krise/041-krise-72-timer.txt) |
| 42 | Shitstorm: vurdering og håndtering | [SKILL.md](skills/shitstorm/SKILL.md) | [.txt](til-andre-ai/krise/042-shitstorm.txt) |
| 43 | Svarregler og kommentarer | [SKILL.md](skills/svar-paa-sociale-medier/SKILL.md) | [.txt](til-andre-ai/krise/043-svar-paa-sociale-medier.txt) |
| 44 | Genopretning efter krise | [SKILL.md](skills/genopretning-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/044-genopretning-efter-krise.txt) |
| 45 | Kriseøvelser, evaluering og træning | [SKILL.md](skills/kriseoevelse-og-traening/SKILL.md) | [.txt](til-andre-ai/krise/045-kriseoevelse-og-traening.txt) |
| 46 | Krise-FAQ og chatbotsvar | [SKILL.md](skills/krise-faq/SKILL.md) | [.txt](til-andre-ai/krise/046-krise-faq.txt) |
| 47 | Talepunkter til kundeservice og frontlinje | [SKILL.md](skills/kundeservice-under-krise/SKILL.md) | [.txt](til-andre-ai/krise/047-kundeservice-under-krise.txt) |
| 48 | Kriseorganisation og standardprocedurer | [SKILL.md](skills/kriseorganisation/SKILL.md) | [.txt](til-andre-ai/krise/048-kriseorganisation.txt) |
| 49 | Medieovervågning og tidlig varsling | [SKILL.md](skills/tidlig-varsling/SKILL.md) | [.txt](til-andre-ai/krise/049-tidlig-varsling.txt) |
| 50 | Produkttilbagekaldelse | [SKILL.md](skills/produkttilbagekaldelse/SKILL.md) | [.txt](til-andre-ai/krise/050-produkttilbagekaldelse.txt) |
| 51 | Cyberangreb og datalæk | [SKILL.md](skills/cyberangreb-og-datalaek/SKILL.md) | [.txt](til-andre-ai/krise/051-cyberangreb-og-datalaek.txt) |
| 52 | Whistleblowersag og alvorlige anklager | [SKILL.md](skills/whistleblowersag/SKILL.md) | [.txt](til-andre-ai/krise/052-whistleblowersag.txt) |
| 53 | Boykot og aktivistkampagner | [SKILL.md](skills/boykot-og-aktivisme/SKILL.md) | [.txt](til-andre-ai/krise/053-boykot-og-aktivisme.txt) |
| 54 | Ulykke, dødsfald og alvorlige hændelser | [SKILL.md](skills/ulykke-og-alvorlig-haendelse/SKILL.md) | [.txt](til-andre-ai/krise/054-ulykke-og-alvorlig-haendelse.txt) |
| 55 | Ledelses- og personsager | [SKILL.md](skills/ledelsessag/SKILL.md) | [.txt](til-andre-ai/krise/055-ledelsessag.txt) |
| 56 | Rygter og misinformation | [SKILL.md](skills/rygter-og-misinformation/SKILL.md) | [.txt](til-andre-ai/krise/056-rygter-og-misinformation.txt) |
| 57 | Risikokommunikation | [SKILL.md](skills/risikokommunikation/SKILL.md) | [.txt](til-andre-ai/krise/057-risikokommunikation.txt) |
| 58 | Beredskabsanalyse | [SKILL.md](skills/beredskabsanalyse/SKILL.md) | [.txt](til-andre-ai/krise/058-beredskabsanalyse.txt) |
| 59 | Medarbejdere under en krise | [SKILL.md](skills/medarbejdermoede-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/059-medarbejdermoede-i-krise.txt) |
| 60 | Erklæringer om ansvar og forpligtelser | [SKILL.md](skills/erklaeringer-og-forpligtelser/SKILL.md) | [.txt](til-andre-ai/krise/060-erklaeringer-og-forpligtelser.txt) |
| 61 | Allierede og tredjepartsstemmer | [SKILL.md](skills/allierede-og-tredjepartsstemmer/SKILL.md) | [.txt](til-andre-ai/krise/061-allierede-og-tredjepartsstemmer.txt) |
| 62 | Økonomiske konsekvenser af en krise | [SKILL.md](skills/oekonomiske-konsekvenser/SKILL.md) | [.txt](til-andre-ai/krise/062-oekonomiske-konsekvenser.txt) |
| 63 | Brand og markedsføring under og efter krise | [SKILL.md](skills/brand-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/063-brand-efter-krise.txt) |
| 64 | Visuel krisekommunikation | [SKILL.md](skills/visuel-krisekommunikation/SKILL.md) | [.txt](til-andre-ai/krise/064-visuel-krisekommunikation.txt) |
| 65 | Casestudie af kriser | [SKILL.md](skills/casestudie-af-kriser/SKILL.md) | [.txt](til-andre-ai/krise/065-casestudie-af-kriser.txt) |
| 66 | Teknologi og værktøjer til krisekommunikation | [SKILL.md](skills/kriseteknologi/SKILL.md) | [.txt](til-andre-ai/krise/066-kriseteknologi.txt) |
| 67 | Krise i forsyningskæden | [SKILL.md](skills/forsyningskaede-krise/SKILL.md) | [.txt](til-andre-ai/krise/067-forsyningskaede-krise.txt) |
| 68 | Læk af interne oplysninger | [SKILL.md](skills/laek-af-interne-oplysninger/SKILL.md) | [.txt](til-andre-ai/krise/068-laek-af-interne-oplysninger.txt) |
| 69 | Dialog med myndigheder under en krise | [SKILL.md](skills/myndighedsdialog-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/069-myndighedsdialog-i-krise.txt) |
| 70 | Hurtigt kriseskema til de første 15 minutter | [SKILL.md](skills/hurtigt-kriseskema/SKILL.md) | [.txt](til-andre-ai/krise/070-hurtigt-kriseskema.txt) |
| 71 | Kronologi og tidslinje | [SKILL.md](skills/kronologi/SKILL.md) | [.txt](til-andre-ai/krise/071-kronologi.txt) |

### Skrivning og indhold (38)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 72 | Kronik og debatindlæg | [SKILL.md](skills/kronik-debatindlaeg/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/072-kronik-debatindlaeg.txt) |
| 73 | Redaktørens gennemgang | [SKILL.md](skills/redaktoer-gennemgang/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/073-redaktoer-gennemgang.txt) |
| 74 | Klarsprog og stilguide | [SKILL.md](skills/klarsprog-og-stilguide/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/074-klarsprog-og-stilguide.txt) |
| 75 | Tilgængelig og inkluderende kommunikation | [SKILL.md](skills/tilgaengelig-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/075-tilgaengelig-kommunikation.txt) |
| 76 | Rubrikker og overskrifter | [SKILL.md](skills/rubrikker-og-overskrifter/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/076-rubrikker-og-overskrifter.txt) |
| 77 | Nyhedsbrev | [SKILL.md](skills/nyhedsbrev/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/077-nyhedsbrev.txt) |
| 78 | Indholdskalender og kampagne på sociale medier | [SKILL.md](skills/indholdskalender/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/078-indholdskalender.txt) |
| 79 | Opslag til Instagram, Facebook, TikTok og Bluesky | [SKILL.md](skills/opslag-til-sociale-medier/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/079-opslag-til-sociale-medier.txt) |
| 80 | SEO, GEO og AI-synlighed | [SKILL.md](skills/seo-geo/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/080-seo-geo.txt) |
| 81 | Brand kontekst dokument til GEO | [SKILL.md](skills/brand-kontekstdokument/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/081-brand-kontekstdokument.txt) |
| 82 | Flersproget og tværkulturel kommunikation | [SKILL.md](skills/tvaerkulturel-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/082-tvaerkulturel-kommunikation.txt) |
| 83 | Organisationens fortælling og Om os | [SKILL.md](skills/organisationens-fortaelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/083-organisationens-fortaelling.txt) |
| 84 | Fagartikel og blogindlæg | [SKILL.md](skills/fagartikel-og-blog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/084-fagartikel-og-blog.txt) |
| 85 | Produkt- og servicetekster | [SKILL.md](skills/produkttekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/085-produkttekster.txt) |
| 86 | Ordliste og forklaring af fagbegreber | [SKILL.md](skills/ordliste/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/086-ordliste.txt) |
| 87 | Bæredygtighedskommunikation uden greenwashing | [SKILL.md](skills/baeredygtighedskommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/087-baeredygtighedskommunikation.txt) |
| 88 | Sammenfatning og resume | [SKILL.md](skills/sammenfatning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/088-sammenfatning.txt) |
| 89 | Event og konference | [SKILL.md](skills/event-og-konference/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/089-event-og-konference.txt) |
| 90 | Podcast: koncept og episoder | [SKILL.md](skills/podcast/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/090-podcast.txt) |
| 91 | Kundecase og referencehistorie | [SKILL.md](skills/kundecase/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/091-kundecase.txt) |
| 92 | Landingsside og kampagneside | [SKILL.md](skills/landingsside/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/092-landingsside.txt) |
| 93 | Hjemmesidetekster og webstruktur | [SKILL.md](skills/hjemmesidetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/093-hjemmesidetekster.txt) |
| 94 | Videomanuskript og drejebog | [SKILL.md](skills/videomanuskript/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/094-videomanuskript.txt) |
| 95 | Billedbrief, billedvalg og billedtekster | [SKILL.md](skills/billedbrief/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/095-billedbrief.txt) |
| 96 | Tal og grafer | [SKILL.md](skills/tal-og-grafer/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/096-tal-og-grafer.txt) |
| 97 | Driftsinformation og varsling af afbrud | [SKILL.md](skills/driftsinformation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/097-driftsinformation.txt) |
| 98 | Breve med dårlige nyheder | [SKILL.md](skills/breve-med-daarlige-nyheder/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/098-breve-med-daarlige-nyheder.txt) |
| 99 | Forskningsformidling | [SKILL.md](skills/forskningsformidling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/099-forskningsformidling.txt) |
| 100 | Fondsansøgning og projektbeskrivelse | [SKILL.md](skills/fondsansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/100-fondsansoegning.txt) |
| 101 | Storytelling | [SKILL.md](skills/storytelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/101-storytelling.txt) |
| 102 | Hvidbog og rapport | [SKILL.md](skills/hvidbog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/102-hvidbog.txt) |
| 103 | Prisansøgning og indstilling | [SKILL.md](skills/prisansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/103-prisansoegning.txt) |
| 104 | FAQ og hjælpetekster | [SKILL.md](skills/faq-og-hjaelpetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/104-faq-og-hjaelpetekster.txt) |
| 105 | Mailkampagne og mailforløb | [SKILL.md](skills/mailkampagne/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/105-mailkampagne.txt) |
| 106 | Annoncetekster | [SKILL.md](skills/annoncetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/106-annoncetekster.txt) |
| 107 | Brugerskabt indhold og konkurrencer | [SKILL.md](skills/brugerskabt-indhold/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/107-brugerskabt-indhold.txt) |
| 108 | Infografik | [SKILL.md](skills/infografik/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/108-infografik.txt) |
| 109 | Skriveråd: det rette ord, skriveblokering og korrektur | [SKILL.md](skills/skriveraad/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/109-skriveraad.txt) |

### LinkedIn (7)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 110 | LinkedIn-opslag | [SKILL.md](skills/linkedin-opslag/SKILL.md) | [.txt](til-andre-ai/linkedin/110-linkedin-opslag.txt) |
| 111 | Fra noter og møder til LinkedIn-opslag | [SKILL.md](skills/fra-noter-til-opslag/SKILL.md) | [.txt](til-andre-ai/linkedin/111-fra-noter-til-opslag.txt) |
| 112 | LinkedIn-karruseller | [SKILL.md](skills/linkedin-karrusel/SKILL.md) | [.txt](til-andre-ai/linkedin/112-linkedin-karrusel.txt) |
| 113 | LinkedIn-strategi for 90 dage | [SKILL.md](skills/linkedin-strategi/SKILL.md) | [.txt](til-andre-ai/linkedin/113-linkedin-strategi.txt) |
| 114 | Analyse af LinkedIn-data | [SKILL.md](skills/linkedin-dataanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/114-linkedin-dataanalyse.txt) |
| 115 | Konkurrentanalyse på LinkedIn | [SKILL.md](skills/linkedin-konkurrentanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/115-linkedin-konkurrentanalyse.txt) |
| 116 | Opslag med graf der beviser pointen | [SKILL.md](skills/opslag-med-bevis/SKILL.md) | [.txt](til-andre-ai/linkedin/116-opslag-med-bevis.txt) |

### Strategi og analyse (30)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 117 | Kommunikationsplan efter OASIS | [SKILL.md](skills/oasis-kommunikationsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/117-oasis-kommunikationsplan.txt) |
| 118 | Adfærdsanalyse med COM-B | [SKILL.md](skills/com-b-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/118-com-b-analyse.txt) |
| 119 | Målgrupper og personas | [SKILL.md](skills/personas/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/119-personas.txt) |
| 120 | Interessentanalyse og stakeholder mapping | [SKILL.md](skills/interessentanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/120-interessentanalyse.txt) |
| 121 | Budskabshus, narrativ og budskabstest | [SKILL.md](skills/budskabshus-og-narrativ/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/121-budskabshus-og-narrativ.txt) |
| 122 | Red team af plan eller kampagne | [SKILL.md](skills/red-team/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/122-red-team.txt) |
| 123 | Effektmåling og evaluering | [SKILL.md](skills/effektmaaling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/123-effektmaaling.txt) |
| 124 | Ledelsesrapport og dashboard | [SKILL.md](skills/ledelsesrapport/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/124-ledelsesrapport.txt) |
| 125 | Spørgeskema og fokusgruppe | [SKILL.md](skills/spoergeskema-fokusgruppe/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/125-spoergeskema-fokusgruppe.txt) |
| 126 | Idéudvikling | [SKILL.md](skills/ideudvikling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/126-ideudvikling.txt) |
| 127 | Budskabstilpasning til målgruppe, kanal og medie | [SKILL.md](skills/budskabstilpasning/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/127-budskabstilpasning.txt) |
| 128 | Kampagnetoolkit til partnere | [SKILL.md](skills/kampagnetoolkit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/128-kampagnetoolkit.txt) |
| 129 | Kommunikationsaudit | [SKILL.md](skills/kommunikationsaudit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/129-kommunikationsaudit.txt) |
| 130 | Kommunikationsstrategi for organisationen | [SKILL.md](skills/kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/130-kommunikationsstrategi.txt) |
| 131 | Brandplatform | [SKILL.md](skills/brandplatform/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/131-brandplatform.txt) |
| 132 | Kreativt brief til bureau og freelancere | [SKILL.md](skills/kreativt-brief/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/132-kreativt-brief.txt) |
| 133 | Udbud, valg og styring af bureau | [SKILL.md](skills/valg-af-bureau/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/133-valg-af-bureau.txt) |
| 134 | Dialog med NGO'er og interesseorganisationer | [SKILL.md](skills/dialog-med-kritiske-organisationer/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/134-dialog-med-kritiske-organisationer.txt) |
| 135 | Medlemskommunikation | [SKILL.md](skills/medlemskommunikation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/135-medlemskommunikation.txt) |
| 136 | Nabo- og lokalsamfundskommunikation | [SKILL.md](skills/naboinformation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/136-naboinformation.txt) |
| 137 | Kommunikation om nye regler og lovkrav | [SKILL.md](skills/nye-regler-og-lovkrav/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/137-nye-regler-og-lovkrav.txt) |
| 138 | Stillingtagen i samfundsdebatten | [SKILL.md](skills/stillingtagen-i-samfundsdebat/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/138-stillingtagen-i-samfundsdebat.txt) |
| 139 | Dilemmaanalyse til ledelsen | [SKILL.md](skills/dilemmaanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/139-dilemmaanalyse.txt) |
| 140 | Kommunikation til partnere og forhandlere | [SKILL.md](skills/partnerkommunikation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/140-partnerkommunikation.txt) |
| 141 | Retorisk analyse og overbevisende argumentation | [SKILL.md](skills/retorisk-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/141-retorisk-analyse.txt) |
| 142 | Stakeholderprofiler: forstå de primære | [SKILL.md](skills/stakeholderprofil/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/142-stakeholderprofil.txt) |
| 143 | Stakeholder-handlingsplan og tracker | [SKILL.md](skills/stakeholder-handlingsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/143-stakeholder-handlingsplan.txt) |
| 144 | Workshop i stakeholder management | [SKILL.md](skills/stakeholder-workshop/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/144-stakeholder-workshop.txt) |
| 145 | Nyt navn og ny identitet | [SKILL.md](skills/nyt-navn-og-identitet/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/145-nyt-navn-og-identitet.txt) |
| 146 | Fusion og opkøb: dag 1 og de første 100 dage | [SKILL.md](skills/fusion-og-opkoeb/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/146-fusion-og-opkoeb.txt) |

### Public affairs (13)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 147 | Screening af lovforslag og regulering | [SKILL.md](skills/lovgivningsscreening/SKILL.md) | [.txt](til-andre-ai/public-affairs/147-lovgivningsscreening.txt) |
| 148 | Analyse af modpartens argumenter | [SKILL.md](skills/modpartens-argumenter/SKILL.md) | [.txt](til-andre-ai/public-affairs/148-modpartens-argumenter.txt) |
| 149 | Argumentstrategi med de 13 argumenter | [SKILL.md](skills/argumentstrategi/SKILL.md) | [.txt](til-andre-ai/public-affairs/149-argumentstrategi.txt) |
| 150 | Høringssvar og politiknotat | [SKILL.md](skills/hoeringssvar/SKILL.md) | [.txt](til-andre-ai/public-affairs/150-hoeringssvar.txt) |
| 151 | Policy brief til embedsværket | [SKILL.md](skills/policy-brief/SKILL.md) | [.txt](til-andre-ai/public-affairs/151-policy-brief.txt) |
| 152 | Udkast til ændringsforslag og lovtekst | [SKILL.md](skills/aendringsforslag/SKILL.md) | [.txt](til-andre-ai/public-affairs/152-aendringsforslag.txt) |
| 153 | Kortlægning af ordførere og partier | [SKILL.md](skills/ordfoererkortlaegning/SKILL.md) | [.txt](til-andre-ai/public-affairs/153-ordfoererkortlaegning.txt) |
| 154 | Politisk timing og det politiske vindue | [SKILL.md](skills/politisk-timing/SKILL.md) | [.txt](til-andre-ai/public-affairs/154-politisk-timing.txt) |
| 155 | Uventede allierede og koalitioner | [SKILL.md](skills/uventede-allierede/SKILL.md) | [.txt](til-andre-ai/public-affairs/155-uventede-allierede.txt) |
| 156 | Møde med politikere og interessevaretagelse | [SKILL.md](skills/politisk-moede/SKILL.md) | [.txt](til-andre-ai/public-affairs/156-politisk-moede.txt) |
| 157 | Rollespil før ministermødet | [SKILL.md](skills/rollespil-ministermoede/SKILL.md) | [.txt](til-andre-ai/public-affairs/157-rollespil-ministermoede.txt) |
| 158 | Mødelog og opfølgning i public affairs | [SKILL.md](skills/moedelog-public-affairs/SKILL.md) | [.txt](til-andre-ai/public-affairs/158-moedelog-public-affairs.txt) |
| 159 | GEO for policyindhold | [SKILL.md](skills/geo-for-policyindhold/SKILL.md) | [.txt](til-andre-ai/public-affairs/159-geo-for-policyindhold.txt) |

### Budget (5)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 160 | Årshjul, budget og ressourceplan | [SKILL.md](skills/aarshjul-og-budget/SKILL.md) | [.txt](til-andre-ai/budget/160-aarshjul-og-budget.txt) |
| 161 | Budgetoplæg der får et ja | [SKILL.md](skills/budgetoplaeg/SKILL.md) | [.txt](til-andre-ai/budget/161-budgetoplaeg.txt) |
| 162 | Budgetprioritering: skær, beskyt og invester | [SKILL.md](skills/budgetprioritering/SKILL.md) | [.txt](til-andre-ai/budget/162-budgetprioritering.txt) |
| 163 | Dokumentér AI-gevinster i budgettet | [SKILL.md](skills/ai-gevinster-i-budgettet/SKILL.md) | [.txt](til-andre-ai/budget/163-ai-gevinster-i-budgettet.txt) |
| 164 | Budgetopfølgning og afvigelser | [SKILL.md](skills/budgetopfoelgning/SKILL.md) | [.txt](til-andre-ai/budget/164-budgetopfoelgning.txt) |

### Intern og ledelse (24)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 165 | Ledertale og talepunkter | [SKILL.md](skills/ledertale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/165-ledertale.txt) |
| 166 | Synlighedsplan og kommunikationsstrategi for CEO'en | [SKILL.md](skills/synlighedsplan-for-ceo/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/166-synlighedsplan-for-ceo.txt) |
| 167 | Ledelse og organisering af kommunikationsafdelingen | [SKILL.md](skills/ledelse-af-kommunikationsafdelingen/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/167-ledelse-af-kommunikationsafdelingen.txt) |
| 168 | Medarbejderbesked og lederkit | [SKILL.md](skills/medarbejderbesked-og-lederkit/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/168-medarbejderbesked-og-lederkit.txt) |
| 169 | Town hall, all hands og stormøder | [SKILL.md](skills/stormoeder-og-all-hands/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/169-stormoeder-og-all-hands.txt) |
| 170 | Opsamling og evaluering af town hall | [SKILL.md](skills/opsamling-paa-town-hall/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/170-opsamling-paa-town-hall.txt) |
| 171 | Forandringskommunikation | [SKILL.md](skills/forandringskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/171-forandringskommunikation.txt) |
| 172 | Briefing til direktion eller minister | [SKILL.md](skills/ledelsesbriefing/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/172-ledelsesbriefing.txt) |
| 173 | Kommunikation i en politisk styret organisation | [SKILL.md](skills/politisk-styret-organisation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/173-politisk-styret-organisation.txt) |
| 174 | Workshop, træning og facilitering | [SKILL.md](skills/workshop-og-traening/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/174-workshop-og-traening.txt) |
| 175 | Retningslinjer for sociale medier | [SKILL.md](skills/sociale-medier-politik/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/175-sociale-medier-politik.txt) |
| 176 | Årsrapport og forord | [SKILL.md](skills/aarsrapport/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/176-aarsrapport.txt) |
| 177 | Interne historier og portrætter | [SKILL.md](skills/interne-historier/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/177-interne-historier.txt) |
| 178 | Præsentation og oplæg | [SKILL.md](skills/praesentation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/178-praesentation.txt) |
| 179 | Ambassadørprogram | [SKILL.md](skills/ambassadoerprogram/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/179-ambassadoerprogram.txt) |
| 180 | Strategi for intern kommunikation | [SKILL.md](skills/intern-kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/180-intern-kommunikationsstrategi.txt) |
| 181 | Onboarding og velkomst af nye medarbejdere | [SKILL.md](skills/onboarding-kommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/181-onboarding-kommunikation.txt) |
| 182 | Ledermail og ledelsesbrev | [SKILL.md](skills/ledermail/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/182-ledermail.txt) |
| 183 | Aktindsigt i kommunikationsarbejdet | [SKILL.md](skills/aktindsigt/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/183-aktindsigt.txt) |
| 184 | Undervisningsforløb i kommunikation | [SKILL.md](skills/undervisningsforloeb/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/184-undervisningsforloeb.txt) |
| 185 | Intern orientering om medieomtale | [SKILL.md](skills/intern-orientering-om-medieomtale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/185-intern-orientering-om-medieomtale.txt) |
| 186 | Kommunikation til og fra bestyrelsen | [SKILL.md](skills/bestyrelseskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/186-bestyrelseskommunikation.txt) |
| 187 | Tillidsvalgte og fagforeninger | [SKILL.md](skills/tillidsvalgte-og-fagforeninger/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/187-tillidsvalgte-og-fagforeninger.txt) |
| 188 | Dagsorden og referat | [SKILL.md](skills/dagsorden-og-referat/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/188-dagsorden-og-referat.txt) |

### Rekruttering (12)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 189 | Jobopslag og rekruttering | [SKILL.md](skills/jobopslag/SKILL.md) | [.txt](til-andre-ai/rekruttering/189-jobopslag.txt) |
| 190 | Employer branding og arbejdsgiverløfte | [SKILL.md](skills/employer-branding/SKILL.md) | [.txt](til-andre-ai/rekruttering/190-employer-branding.txt) |
| 191 | Mandat og kravprofil for en kommunikationschef | [SKILL.md](skills/mandat-og-kravprofil/SKILL.md) | [.txt](til-andre-ai/rekruttering/191-mandat-og-kravprofil.txt) |
| 192 | Kandidatbrief | [SKILL.md](skills/kandidatbrief/SKILL.md) | [.txt](til-andre-ai/rekruttering/192-kandidatbrief.txt) |
| 193 | Rekrutteringsproces for kommunikationsledere | [SKILL.md](skills/rekrutteringsproces/SKILL.md) | [.txt](til-andre-ai/rekruttering/193-rekrutteringsproces.txt) |
| 194 | Samtaleguide og vurdering af kandidater | [SKILL.md](skills/samtaleguide-og-vurdering/SKILL.md) | [.txt](til-andre-ai/rekruttering/194-samtaleguide-og-vurdering.txt) |
| 195 | Afslag og tilbagemelding til kandidater | [SKILL.md](skills/afslag-og-tilbagemelding/SKILL.md) | [.txt](til-andre-ai/rekruttering/195-afslag-og-tilbagemelding.txt) |
| 196 | De første 100 dage og måned ni | [SKILL.md](skills/de-foerste-100-dage/SKILL.md) | [.txt](til-andre-ai/rekruttering/196-de-foerste-100-dage.txt) |
| 197 | Forberedelse til jobsamtalen | [SKILL.md](skills/forberedelse-til-jobsamtalen/SKILL.md) | [.txt](til-andre-ai/rekruttering/197-forberedelse-til-jobsamtalen.txt) |
| 198 | Plan for kaffemøder når du søger job | [SKILL.md](skills/kaffemoeder-plan/SKILL.md) | [.txt](til-andre-ai/rekruttering/198-kaffemoeder-plan.txt) |
| 199 | Kaffemødet og opfølgningen | [SKILL.md](skills/kaffemoedet-og-opfoelgning/SKILL.md) | [.txt](til-andre-ai/rekruttering/199-kaffemoedet-og-opfoelgning.txt) |
| 200 | Fra kaffemøde til konsulentopgave | [SKILL.md](skills/fra-kaffemoede-til-opgave/SKILL.md) | [.txt](til-andre-ai/rekruttering/200-fra-kaffemoede-til-opgave.txt) |

### Smart Brevity (3)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 201 | Smart Brevity: format og genrer | [SKILL.md](skills/smart-brevity-grundformat/SKILL.md) | [.txt](til-andre-ai/smart-brevity/201-smart-brevity-grundformat.txt) |
| 202 | Smart Brevity: kriseopdatering | [SKILL.md](skills/smart-brevity-krisebesked/SKILL.md) | [.txt](til-andre-ai/smart-brevity/202-smart-brevity-krisebesked.txt) |
| 203 | Smart Brevity som husstil | [SKILL.md](skills/smart-brevity-husstil/SKILL.md) | [.txt](til-andre-ai/smart-brevity/203-smart-brevity-husstil.txt) |

### Mediemåling (11)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 204 | PR-KPI'er og måleramme | [SKILL.md](skills/pr-kpi-raamevaerk/SKILL.md) | [.txt](til-andre-ai/mediemaaling/204-pr-kpi-raamevaerk.txt) |
| 205 | Share of voice, prominens og spredning | [SKILL.md](skills/share-of-voice-og-prominens/SKILL.md) | [.txt](til-andre-ai/mediemaaling/205-share-of-voice-og-prominens.txt) |
| 206 | Tone, følelser og framing | [SKILL.md](skills/tone-og-framing/SKILL.md) | [.txt](til-andre-ai/mediemaaling/206-tone-og-framing.txt) |
| 207 | Budskabsgennemslag og talspersoner | [SKILL.md](skills/budskabsgennemslag/SKILL.md) | [.txt](til-andre-ai/mediemaaling/207-budskabsgennemslag.txt) |
| 208 | Temaer, dagsorden og ejerskab af emner | [SKILL.md](skills/temaer-og-dagsorden/SKILL.md) | [.txt](til-andre-ai/mediemaaling/208-temaer-og-dagsorden.txt) |
| 209 | Journalister og proaktiv presseindsats | [SKILL.md](skills/journalistanalyse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/209-journalistanalyse.txt) |
| 210 | Omdømmerisici i mediebilledet | [SKILL.md](skills/omdoemmerisici-i-medierne/SKILL.md) | [.txt](til-andre-ai/mediemaaling/210-omdoemmerisici-i-medierne.txt) |
| 211 | PR-effekt på trafik, søgning og AI-svar | [SKILL.md](skills/pr-trafik-og-soegning/SKILL.md) | [.txt](til-andre-ai/mediemaaling/211-pr-trafik-og-soegning.txt) |
| 212 | Engagement, indflydelse og tredjepartsvalidering | [SKILL.md](skills/engagement-og-indflydelse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/212-engagement-og-indflydelse.txt) |
| 213 | Narrativ hastighed og spredning | [SKILL.md](skills/narrativ-hastighed/SKILL.md) | [.txt](til-andre-ai/mediemaaling/213-narrativ-hastighed.txt) |
| 214 | Analysebrief til AI i måling | [SKILL.md](skills/analysebrief-til-maaling/SKILL.md) | [.txt](til-andre-ai/mediemaaling/214-analysebrief-til-maaling.txt) |

## Kilder og licens

Metoderne bygger på Copenhagen Review of Communications promptbiblioteker om kommunikation og krisekommunikation, på GCS Assist fra den britiske regeringskommunikation (Apache 2.0) og på inspiration fra Gudeas Complete Claude Guide for Comms. Al tekst er skrevet til biblioteket.

Udgivet under CC BY 4.0, se [LICENS.md](LICENS.md). De dele, der er tilpasset fra GCS Assist, er også under Apache 2.0, se [APACHE-2.0.txt](APACHE-2.0.txt).

Skills forbereder arbejdet. De er ikke juridisk rådgivning, og du står selv inde for det, du sender ud.
