# 212 AI-skills til kommunikationsfolk

212 færdige arbejdsmetoder på dansk til presse, krise, skrivning, strategi, intern kommunikation, Smart Brevity og mediemåling. De virker i Claude som skills og i ChatGPT, Microsoft 365 Copilot og Gemini som instruktioner.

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

### Presse og medier (27)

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
| 18 | Influencer- og skabersamarbejde | [SKILL.md](skills/influencersamarbejde/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/018-influencersamarbejde.txt) |
| 19 | Presseliste og medierelationer | [SKILL.md](skills/presseliste-og-relationer/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/019-presseliste-og-relationer.txt) |
| 20 | Teknisk briefing | [SKILL.md](skills/teknisk-briefing/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/020-teknisk-briefing.txt) |
| 21 | Investor- og aktionærkommunikation | [SKILL.md](skills/investorkommunikation/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/021-investorkommunikation.txt) |
| 22 | Talspersoner og talspersonsmatrix | [SKILL.md](skills/talspersoner/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/022-talspersoner.txt) |
| 23 | Medieanalyse af dækningen | [SKILL.md](skills/medieanalyse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/023-medieanalyse.txt) |
| 24 | Pressevagt og håndtering af henvendelser | [SKILL.md](skills/pressevagt/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/024-pressevagt.txt) |
| 25 | Internationale medier | [SKILL.md](skills/internationale-medier/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/025-internationale-medier.txt) |
| 26 | Pressebesøg og presseture | [SKILL.md](skills/pressebesoeg/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/026-pressebesoeg.txt) |
| 27 | Interviewforløbet fra henvendelse til opfølgning | [SKILL.md](skills/interviewforloeb/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/027-interviewforloeb.txt) |
| 28 | Spørgsmålsfælder, brobygning og afbrydelser | [SKILL.md](skills/spoergsmaalsfaelder-og-brobygning/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/028-spoergsmaalsfaelder-og-brobygning.txt) |
| 29 | Gæst i en podcast | [SKILL.md](skills/gaest-i-podcast/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/029-gaest-i-podcast.txt) |
| 30 | Interview der bliver til omtale | [SKILL.md](skills/interview-der-giver-omtale/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/030-interview-der-giver-omtale.txt) |
| 31 | Medieformater: tv, radio, video og telefon | [SKILL.md](skills/medieformater/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/031-medieformater.txt) |
| 32 | Evaluering af et interview | [SKILL.md](skills/interviewevaluering/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/032-interviewevaluering.txt) |
| 33 | Fageksperter som kilder i medierne | [SKILL.md](skills/fageksperter-som-kilder/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/033-fageksperter-som-kilder.txt) |
| 34 | Ekspertkommentar til dagens nyheder | [SKILL.md](skills/ekspertkommentar-til-nyheder/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/034-ekspertkommentar-til-nyheder.txt) |
| 35 | Briefing af presse og analytikere før lancering | [SKILL.md](skills/lanceringsbriefing/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/035-lanceringsbriefing.txt) |

### Krise (34)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 36 | Kriseplan (STOP eller 14 dele) | [SKILL.md](skills/kriseplan/SKILL.md) | [.txt](til-andre-ai/krise/036-kriseplan.txt) |
| 37 | Krisescenarier og holdingstatements | [SKILL.md](skills/krisescenarier/SKILL.md) | [.txt](til-andre-ai/krise/037-krisescenarier.txt) |
| 38 | Kriseudmelding og undskyldning | [SKILL.md](skills/kriseudmelding/SKILL.md) | [.txt](til-andre-ai/krise/038-kriseudmelding.txt) |
| 39 | De første 72 timer | [SKILL.md](skills/krise-72-timer/SKILL.md) | [.txt](til-andre-ai/krise/039-krise-72-timer.txt) |
| 40 | Shitstorm: vurdering og håndtering | [SKILL.md](skills/shitstorm/SKILL.md) | [.txt](til-andre-ai/krise/040-shitstorm.txt) |
| 41 | Svarregler og kommentarer | [SKILL.md](skills/svar-paa-sociale-medier/SKILL.md) | [.txt](til-andre-ai/krise/041-svar-paa-sociale-medier.txt) |
| 42 | Genopretning efter krise | [SKILL.md](skills/genopretning-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/042-genopretning-efter-krise.txt) |
| 43 | Kriseøvelser, evaluering og træning | [SKILL.md](skills/kriseoevelse-og-traening/SKILL.md) | [.txt](til-andre-ai/krise/043-kriseoevelse-og-traening.txt) |
| 44 | Krise-FAQ og chatbotsvar | [SKILL.md](skills/krise-faq/SKILL.md) | [.txt](til-andre-ai/krise/044-krise-faq.txt) |
| 45 | Talepunkter til kundeservice og frontlinje | [SKILL.md](skills/kundeservice-under-krise/SKILL.md) | [.txt](til-andre-ai/krise/045-kundeservice-under-krise.txt) |
| 46 | Kriseorganisation og standardprocedurer | [SKILL.md](skills/kriseorganisation/SKILL.md) | [.txt](til-andre-ai/krise/046-kriseorganisation.txt) |
| 47 | Medieovervågning og tidlig varsling | [SKILL.md](skills/tidlig-varsling/SKILL.md) | [.txt](til-andre-ai/krise/047-tidlig-varsling.txt) |
| 48 | Produkttilbagekaldelse | [SKILL.md](skills/produkttilbagekaldelse/SKILL.md) | [.txt](til-andre-ai/krise/048-produkttilbagekaldelse.txt) |
| 49 | Cyberangreb og datalæk | [SKILL.md](skills/cyberangreb-og-datalaek/SKILL.md) | [.txt](til-andre-ai/krise/049-cyberangreb-og-datalaek.txt) |
| 50 | Whistleblowersag og alvorlige anklager | [SKILL.md](skills/whistleblowersag/SKILL.md) | [.txt](til-andre-ai/krise/050-whistleblowersag.txt) |
| 51 | Boykot og aktivistkampagner | [SKILL.md](skills/boykot-og-aktivisme/SKILL.md) | [.txt](til-andre-ai/krise/051-boykot-og-aktivisme.txt) |
| 52 | Ulykke, dødsfald og alvorlige hændelser | [SKILL.md](skills/ulykke-og-alvorlig-haendelse/SKILL.md) | [.txt](til-andre-ai/krise/052-ulykke-og-alvorlig-haendelse.txt) |
| 53 | Ledelses- og personsager | [SKILL.md](skills/ledelsessag/SKILL.md) | [.txt](til-andre-ai/krise/053-ledelsessag.txt) |
| 54 | Rygter og misinformation | [SKILL.md](skills/rygter-og-misinformation/SKILL.md) | [.txt](til-andre-ai/krise/054-rygter-og-misinformation.txt) |
| 55 | Risikokommunikation | [SKILL.md](skills/risikokommunikation/SKILL.md) | [.txt](til-andre-ai/krise/055-risikokommunikation.txt) |
| 56 | Beredskabsanalyse | [SKILL.md](skills/beredskabsanalyse/SKILL.md) | [.txt](til-andre-ai/krise/056-beredskabsanalyse.txt) |
| 57 | Medarbejdere under en krise | [SKILL.md](skills/medarbejdermoede-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/057-medarbejdermoede-i-krise.txt) |
| 58 | Erklæringer om ansvar og forpligtelser | [SKILL.md](skills/erklaeringer-og-forpligtelser/SKILL.md) | [.txt](til-andre-ai/krise/058-erklaeringer-og-forpligtelser.txt) |
| 59 | Allierede og tredjepartsstemmer | [SKILL.md](skills/allierede-og-tredjepartsstemmer/SKILL.md) | [.txt](til-andre-ai/krise/059-allierede-og-tredjepartsstemmer.txt) |
| 60 | Økonomiske konsekvenser af en krise | [SKILL.md](skills/oekonomiske-konsekvenser/SKILL.md) | [.txt](til-andre-ai/krise/060-oekonomiske-konsekvenser.txt) |
| 61 | Brand og markedsføring under og efter krise | [SKILL.md](skills/brand-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/061-brand-efter-krise.txt) |
| 62 | Visuel krisekommunikation | [SKILL.md](skills/visuel-krisekommunikation/SKILL.md) | [.txt](til-andre-ai/krise/062-visuel-krisekommunikation.txt) |
| 63 | Casestudie af kriser | [SKILL.md](skills/casestudie-af-kriser/SKILL.md) | [.txt](til-andre-ai/krise/063-casestudie-af-kriser.txt) |
| 64 | Teknologi og værktøjer til krisekommunikation | [SKILL.md](skills/kriseteknologi/SKILL.md) | [.txt](til-andre-ai/krise/064-kriseteknologi.txt) |
| 65 | Krise i forsyningskæden | [SKILL.md](skills/forsyningskaede-krise/SKILL.md) | [.txt](til-andre-ai/krise/065-forsyningskaede-krise.txt) |
| 66 | Læk af interne oplysninger | [SKILL.md](skills/laek-af-interne-oplysninger/SKILL.md) | [.txt](til-andre-ai/krise/066-laek-af-interne-oplysninger.txt) |
| 67 | Dialog med myndigheder under en krise | [SKILL.md](skills/myndighedsdialog-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/067-myndighedsdialog-i-krise.txt) |
| 68 | Hurtigt kriseskema til de første 15 minutter | [SKILL.md](skills/hurtigt-kriseskema/SKILL.md) | [.txt](til-andre-ai/krise/068-hurtigt-kriseskema.txt) |
| 69 | Kronologi og tidslinje | [SKILL.md](skills/kronologi/SKILL.md) | [.txt](til-andre-ai/krise/069-kronologi.txt) |

### Skrivning og indhold (38)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 70 | Kronik og debatindlæg | [SKILL.md](skills/kronik-debatindlaeg/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/070-kronik-debatindlaeg.txt) |
| 71 | Redaktørens gennemgang | [SKILL.md](skills/redaktoer-gennemgang/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/071-redaktoer-gennemgang.txt) |
| 72 | Klarsprog og stilguide | [SKILL.md](skills/klarsprog-og-stilguide/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/072-klarsprog-og-stilguide.txt) |
| 73 | Tilgængelig og inkluderende kommunikation | [SKILL.md](skills/tilgaengelig-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/073-tilgaengelig-kommunikation.txt) |
| 74 | Rubrikker og overskrifter | [SKILL.md](skills/rubrikker-og-overskrifter/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/074-rubrikker-og-overskrifter.txt) |
| 75 | Nyhedsbrev | [SKILL.md](skills/nyhedsbrev/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/075-nyhedsbrev.txt) |
| 76 | Indholdskalender og kampagne på sociale medier | [SKILL.md](skills/indholdskalender/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/076-indholdskalender.txt) |
| 77 | Opslag til Instagram, Facebook, TikTok og Bluesky | [SKILL.md](skills/opslag-til-sociale-medier/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/077-opslag-til-sociale-medier.txt) |
| 78 | SEO, GEO og AI-synlighed | [SKILL.md](skills/seo-geo/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/078-seo-geo.txt) |
| 79 | Brand kontekst dokument til GEO | [SKILL.md](skills/brand-kontekstdokument/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/079-brand-kontekstdokument.txt) |
| 80 | Flersproget og tværkulturel kommunikation | [SKILL.md](skills/tvaerkulturel-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/080-tvaerkulturel-kommunikation.txt) |
| 81 | Organisationens fortælling og Om os | [SKILL.md](skills/organisationens-fortaelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/081-organisationens-fortaelling.txt) |
| 82 | Fagartikel og blogindlæg | [SKILL.md](skills/fagartikel-og-blog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/082-fagartikel-og-blog.txt) |
| 83 | Produkt- og servicetekster | [SKILL.md](skills/produkttekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/083-produkttekster.txt) |
| 84 | Ordliste og forklaring af fagbegreber | [SKILL.md](skills/ordliste/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/084-ordliste.txt) |
| 85 | Bæredygtighedskommunikation uden greenwashing | [SKILL.md](skills/baeredygtighedskommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/085-baeredygtighedskommunikation.txt) |
| 86 | Sammenfatning og resume | [SKILL.md](skills/sammenfatning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/086-sammenfatning.txt) |
| 87 | Event og konference | [SKILL.md](skills/event-og-konference/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/087-event-og-konference.txt) |
| 88 | Podcast: koncept og episoder | [SKILL.md](skills/podcast/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/088-podcast.txt) |
| 89 | Kundecase og referencehistorie | [SKILL.md](skills/kundecase/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/089-kundecase.txt) |
| 90 | Landingsside og kampagneside | [SKILL.md](skills/landingsside/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/090-landingsside.txt) |
| 91 | Hjemmesidetekster og webstruktur | [SKILL.md](skills/hjemmesidetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/091-hjemmesidetekster.txt) |
| 92 | Videomanuskript og drejebog | [SKILL.md](skills/videomanuskript/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/092-videomanuskript.txt) |
| 93 | Billedbrief, billedvalg og billedtekster | [SKILL.md](skills/billedbrief/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/093-billedbrief.txt) |
| 94 | Tal og grafer | [SKILL.md](skills/tal-og-grafer/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/094-tal-og-grafer.txt) |
| 95 | Driftsinformation og varsling af afbrud | [SKILL.md](skills/driftsinformation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/095-driftsinformation.txt) |
| 96 | Breve med dårlige nyheder | [SKILL.md](skills/breve-med-daarlige-nyheder/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/096-breve-med-daarlige-nyheder.txt) |
| 97 | Forskningsformidling | [SKILL.md](skills/forskningsformidling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/097-forskningsformidling.txt) |
| 98 | Fondsansøgning og projektbeskrivelse | [SKILL.md](skills/fondsansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/098-fondsansoegning.txt) |
| 99 | Storytelling | [SKILL.md](skills/storytelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/099-storytelling.txt) |
| 100 | Hvidbog og rapport | [SKILL.md](skills/hvidbog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/100-hvidbog.txt) |
| 101 | Prisansøgning og indstilling | [SKILL.md](skills/prisansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/101-prisansoegning.txt) |
| 102 | FAQ og hjælpetekster | [SKILL.md](skills/faq-og-hjaelpetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/102-faq-og-hjaelpetekster.txt) |
| 103 | Mailkampagne og mailforløb | [SKILL.md](skills/mailkampagne/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/103-mailkampagne.txt) |
| 104 | Annoncetekster | [SKILL.md](skills/annoncetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/104-annoncetekster.txt) |
| 105 | Brugerskabt indhold og konkurrencer | [SKILL.md](skills/brugerskabt-indhold/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/105-brugerskabt-indhold.txt) |
| 106 | Infografik | [SKILL.md](skills/infografik/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/106-infografik.txt) |
| 107 | Skriveråd: det rette ord, skriveblokering og korrektur | [SKILL.md](skills/skriveraad/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/107-skriveraad.txt) |

### LinkedIn (7)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 108 | LinkedIn-opslag | [SKILL.md](skills/linkedin-opslag/SKILL.md) | [.txt](til-andre-ai/linkedin/108-linkedin-opslag.txt) |
| 109 | Fra noter og møder til LinkedIn-opslag | [SKILL.md](skills/fra-noter-til-opslag/SKILL.md) | [.txt](til-andre-ai/linkedin/109-fra-noter-til-opslag.txt) |
| 110 | LinkedIn-karruseller | [SKILL.md](skills/linkedin-karrusel/SKILL.md) | [.txt](til-andre-ai/linkedin/110-linkedin-karrusel.txt) |
| 111 | LinkedIn-strategi for 90 dage | [SKILL.md](skills/linkedin-strategi/SKILL.md) | [.txt](til-andre-ai/linkedin/111-linkedin-strategi.txt) |
| 112 | Analyse af LinkedIn-data | [SKILL.md](skills/linkedin-dataanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/112-linkedin-dataanalyse.txt) |
| 113 | Konkurrentanalyse på LinkedIn | [SKILL.md](skills/linkedin-konkurrentanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/113-linkedin-konkurrentanalyse.txt) |
| 114 | Opslag med graf der beviser pointen | [SKILL.md](skills/opslag-med-bevis/SKILL.md) | [.txt](til-andre-ai/linkedin/114-opslag-med-bevis.txt) |

### Strategi og analyse (30)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 115 | Kommunikationsplan efter OASIS | [SKILL.md](skills/oasis-kommunikationsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/115-oasis-kommunikationsplan.txt) |
| 116 | Adfærdsanalyse med COM-B | [SKILL.md](skills/com-b-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/116-com-b-analyse.txt) |
| 117 | Målgrupper og personas | [SKILL.md](skills/personas/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/117-personas.txt) |
| 118 | Interessentanalyse og stakeholder mapping | [SKILL.md](skills/interessentanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/118-interessentanalyse.txt) |
| 119 | Budskabshus, narrativ og budskabstest | [SKILL.md](skills/budskabshus-og-narrativ/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/119-budskabshus-og-narrativ.txt) |
| 120 | Red team af plan eller kampagne | [SKILL.md](skills/red-team/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/120-red-team.txt) |
| 121 | Effektmåling og evaluering | [SKILL.md](skills/effektmaaling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/121-effektmaaling.txt) |
| 122 | Ledelsesrapport og dashboard | [SKILL.md](skills/ledelsesrapport/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/122-ledelsesrapport.txt) |
| 123 | Spørgeskema og fokusgruppe | [SKILL.md](skills/spoergeskema-fokusgruppe/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/123-spoergeskema-fokusgruppe.txt) |
| 124 | Idéudvikling | [SKILL.md](skills/ideudvikling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/124-ideudvikling.txt) |
| 125 | Budskabstilpasning til målgruppe, kanal og medie | [SKILL.md](skills/budskabstilpasning/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/125-budskabstilpasning.txt) |
| 126 | Kampagnetoolkit til partnere | [SKILL.md](skills/kampagnetoolkit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/126-kampagnetoolkit.txt) |
| 127 | Kommunikationsaudit | [SKILL.md](skills/kommunikationsaudit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/127-kommunikationsaudit.txt) |
| 128 | Kommunikationsstrategi for organisationen | [SKILL.md](skills/kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/128-kommunikationsstrategi.txt) |
| 129 | Brandplatform | [SKILL.md](skills/brandplatform/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/129-brandplatform.txt) |
| 130 | Kreativt brief til bureau og freelancere | [SKILL.md](skills/kreativt-brief/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/130-kreativt-brief.txt) |
| 131 | Udbud, valg og styring af bureau | [SKILL.md](skills/valg-af-bureau/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/131-valg-af-bureau.txt) |
| 132 | Dialog med NGO'er og interesseorganisationer | [SKILL.md](skills/dialog-med-kritiske-organisationer/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/132-dialog-med-kritiske-organisationer.txt) |
| 133 | Medlemskommunikation | [SKILL.md](skills/medlemskommunikation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/133-medlemskommunikation.txt) |
| 134 | Nabo- og lokalsamfundskommunikation | [SKILL.md](skills/naboinformation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/134-naboinformation.txt) |
| 135 | Kommunikation om nye regler og lovkrav | [SKILL.md](skills/nye-regler-og-lovkrav/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/135-nye-regler-og-lovkrav.txt) |
| 136 | Stillingtagen i samfundsdebatten | [SKILL.md](skills/stillingtagen-i-samfundsdebat/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/136-stillingtagen-i-samfundsdebat.txt) |
| 137 | Dilemmaanalyse til ledelsen | [SKILL.md](skills/dilemmaanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/137-dilemmaanalyse.txt) |
| 138 | Kommunikation til partnere og forhandlere | [SKILL.md](skills/partnerkommunikation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/138-partnerkommunikation.txt) |
| 139 | Retorisk analyse og overbevisende argumentation | [SKILL.md](skills/retorisk-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/139-retorisk-analyse.txt) |
| 140 | Stakeholderprofiler: forstå de primære | [SKILL.md](skills/stakeholderprofil/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/140-stakeholderprofil.txt) |
| 141 | Stakeholder-handlingsplan og tracker | [SKILL.md](skills/stakeholder-handlingsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/141-stakeholder-handlingsplan.txt) |
| 142 | Workshop i stakeholder management | [SKILL.md](skills/stakeholder-workshop/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/142-stakeholder-workshop.txt) |
| 143 | Nyt navn og ny identitet | [SKILL.md](skills/nyt-navn-og-identitet/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/143-nyt-navn-og-identitet.txt) |
| 144 | Fusion og opkøb: dag 1 og de første 100 dage | [SKILL.md](skills/fusion-og-opkoeb/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/144-fusion-og-opkoeb.txt) |

### Public affairs (13)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 145 | Screening af lovforslag og regulering | [SKILL.md](skills/lovgivningsscreening/SKILL.md) | [.txt](til-andre-ai/public-affairs/145-lovgivningsscreening.txt) |
| 146 | Analyse af modpartens argumenter | [SKILL.md](skills/modpartens-argumenter/SKILL.md) | [.txt](til-andre-ai/public-affairs/146-modpartens-argumenter.txt) |
| 147 | Argumentstrategi med de 13 argumenter | [SKILL.md](skills/argumentstrategi/SKILL.md) | [.txt](til-andre-ai/public-affairs/147-argumentstrategi.txt) |
| 148 | Høringssvar og politiknotat | [SKILL.md](skills/hoeringssvar/SKILL.md) | [.txt](til-andre-ai/public-affairs/148-hoeringssvar.txt) |
| 149 | Policy brief til embedsværket | [SKILL.md](skills/policy-brief/SKILL.md) | [.txt](til-andre-ai/public-affairs/149-policy-brief.txt) |
| 150 | Udkast til ændringsforslag og lovtekst | [SKILL.md](skills/aendringsforslag/SKILL.md) | [.txt](til-andre-ai/public-affairs/150-aendringsforslag.txt) |
| 151 | Kortlægning af ordførere og partier | [SKILL.md](skills/ordfoererkortlaegning/SKILL.md) | [.txt](til-andre-ai/public-affairs/151-ordfoererkortlaegning.txt) |
| 152 | Politisk timing og det politiske vindue | [SKILL.md](skills/politisk-timing/SKILL.md) | [.txt](til-andre-ai/public-affairs/152-politisk-timing.txt) |
| 153 | Uventede allierede og koalitioner | [SKILL.md](skills/uventede-allierede/SKILL.md) | [.txt](til-andre-ai/public-affairs/153-uventede-allierede.txt) |
| 154 | Møde med politikere og interessevaretagelse | [SKILL.md](skills/politisk-moede/SKILL.md) | [.txt](til-andre-ai/public-affairs/154-politisk-moede.txt) |
| 155 | Rollespil før ministermødet | [SKILL.md](skills/rollespil-ministermoede/SKILL.md) | [.txt](til-andre-ai/public-affairs/155-rollespil-ministermoede.txt) |
| 156 | Mødelog og opfølgning i public affairs | [SKILL.md](skills/moedelog-public-affairs/SKILL.md) | [.txt](til-andre-ai/public-affairs/156-moedelog-public-affairs.txt) |
| 157 | GEO for policyindhold | [SKILL.md](skills/geo-for-policyindhold/SKILL.md) | [.txt](til-andre-ai/public-affairs/157-geo-for-policyindhold.txt) |

### Budget (5)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 158 | Årshjul, budget og ressourceplan | [SKILL.md](skills/aarshjul-og-budget/SKILL.md) | [.txt](til-andre-ai/budget/158-aarshjul-og-budget.txt) |
| 159 | Budgetoplæg der får et ja | [SKILL.md](skills/budgetoplaeg/SKILL.md) | [.txt](til-andre-ai/budget/159-budgetoplaeg.txt) |
| 160 | Budgetprioritering: skær, beskyt og invester | [SKILL.md](skills/budgetprioritering/SKILL.md) | [.txt](til-andre-ai/budget/160-budgetprioritering.txt) |
| 161 | Dokumentér AI-gevinster i budgettet | [SKILL.md](skills/ai-gevinster-i-budgettet/SKILL.md) | [.txt](til-andre-ai/budget/161-ai-gevinster-i-budgettet.txt) |
| 162 | Budgetopfølgning og afvigelser | [SKILL.md](skills/budgetopfoelgning/SKILL.md) | [.txt](til-andre-ai/budget/162-budgetopfoelgning.txt) |

### Intern og ledelse (24)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 163 | Ledertale og talepunkter | [SKILL.md](skills/ledertale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/163-ledertale.txt) |
| 164 | Synlighedsplan og kommunikationsstrategi for CEO'en | [SKILL.md](skills/synlighedsplan-for-ceo/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/164-synlighedsplan-for-ceo.txt) |
| 165 | Ledelse og organisering af kommunikationsafdelingen | [SKILL.md](skills/ledelse-af-kommunikationsafdelingen/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/165-ledelse-af-kommunikationsafdelingen.txt) |
| 166 | Medarbejderbesked og lederkit | [SKILL.md](skills/medarbejderbesked-og-lederkit/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/166-medarbejderbesked-og-lederkit.txt) |
| 167 | Town hall, all hands og stormøder | [SKILL.md](skills/stormoeder-og-all-hands/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/167-stormoeder-og-all-hands.txt) |
| 168 | Opsamling og evaluering af town hall | [SKILL.md](skills/opsamling-paa-town-hall/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/168-opsamling-paa-town-hall.txt) |
| 169 | Forandringskommunikation | [SKILL.md](skills/forandringskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/169-forandringskommunikation.txt) |
| 170 | Briefing til direktion eller minister | [SKILL.md](skills/ledelsesbriefing/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/170-ledelsesbriefing.txt) |
| 171 | Kommunikation i en politisk styret organisation | [SKILL.md](skills/politisk-styret-organisation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/171-politisk-styret-organisation.txt) |
| 172 | Workshop, træning og facilitering | [SKILL.md](skills/workshop-og-traening/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/172-workshop-og-traening.txt) |
| 173 | Retningslinjer for sociale medier | [SKILL.md](skills/sociale-medier-politik/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/173-sociale-medier-politik.txt) |
| 174 | Årsrapport og forord | [SKILL.md](skills/aarsrapport/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/174-aarsrapport.txt) |
| 175 | Interne historier og portrætter | [SKILL.md](skills/interne-historier/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/175-interne-historier.txt) |
| 176 | Præsentation og oplæg | [SKILL.md](skills/praesentation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/176-praesentation.txt) |
| 177 | Ambassadørprogram | [SKILL.md](skills/ambassadoerprogram/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/177-ambassadoerprogram.txt) |
| 178 | Strategi for intern kommunikation | [SKILL.md](skills/intern-kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/178-intern-kommunikationsstrategi.txt) |
| 179 | Onboarding og velkomst af nye medarbejdere | [SKILL.md](skills/onboarding-kommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/179-onboarding-kommunikation.txt) |
| 180 | Ledermail og ledelsesbrev | [SKILL.md](skills/ledermail/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/180-ledermail.txt) |
| 181 | Aktindsigt i kommunikationsarbejdet | [SKILL.md](skills/aktindsigt/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/181-aktindsigt.txt) |
| 182 | Undervisningsforløb i kommunikation | [SKILL.md](skills/undervisningsforloeb/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/182-undervisningsforloeb.txt) |
| 183 | Intern orientering om medieomtale | [SKILL.md](skills/intern-orientering-om-medieomtale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/183-intern-orientering-om-medieomtale.txt) |
| 184 | Kommunikation til og fra bestyrelsen | [SKILL.md](skills/bestyrelseskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/184-bestyrelseskommunikation.txt) |
| 185 | Tillidsvalgte og fagforeninger | [SKILL.md](skills/tillidsvalgte-og-fagforeninger/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/185-tillidsvalgte-og-fagforeninger.txt) |
| 186 | Dagsorden og referat | [SKILL.md](skills/dagsorden-og-referat/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/186-dagsorden-og-referat.txt) |

### Rekruttering (12)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 187 | Jobopslag og rekruttering | [SKILL.md](skills/jobopslag/SKILL.md) | [.txt](til-andre-ai/rekruttering/187-jobopslag.txt) |
| 188 | Employer branding og arbejdsgiverløfte | [SKILL.md](skills/employer-branding/SKILL.md) | [.txt](til-andre-ai/rekruttering/188-employer-branding.txt) |
| 189 | Mandat og kravprofil for en kommunikationschef | [SKILL.md](skills/mandat-og-kravprofil/SKILL.md) | [.txt](til-andre-ai/rekruttering/189-mandat-og-kravprofil.txt) |
| 190 | Kandidatbrief | [SKILL.md](skills/kandidatbrief/SKILL.md) | [.txt](til-andre-ai/rekruttering/190-kandidatbrief.txt) |
| 191 | Rekrutteringsproces for kommunikationsledere | [SKILL.md](skills/rekrutteringsproces/SKILL.md) | [.txt](til-andre-ai/rekruttering/191-rekrutteringsproces.txt) |
| 192 | Samtaleguide og vurdering af kandidater | [SKILL.md](skills/samtaleguide-og-vurdering/SKILL.md) | [.txt](til-andre-ai/rekruttering/192-samtaleguide-og-vurdering.txt) |
| 193 | Afslag og tilbagemelding til kandidater | [SKILL.md](skills/afslag-og-tilbagemelding/SKILL.md) | [.txt](til-andre-ai/rekruttering/193-afslag-og-tilbagemelding.txt) |
| 194 | De første 100 dage og måned ni | [SKILL.md](skills/de-foerste-100-dage/SKILL.md) | [.txt](til-andre-ai/rekruttering/194-de-foerste-100-dage.txt) |
| 195 | Forberedelse til jobsamtalen | [SKILL.md](skills/forberedelse-til-jobsamtalen/SKILL.md) | [.txt](til-andre-ai/rekruttering/195-forberedelse-til-jobsamtalen.txt) |
| 196 | Plan for kaffemøder når du søger job | [SKILL.md](skills/kaffemoeder-plan/SKILL.md) | [.txt](til-andre-ai/rekruttering/196-kaffemoeder-plan.txt) |
| 197 | Kaffemødet og opfølgningen | [SKILL.md](skills/kaffemoedet-og-opfoelgning/SKILL.md) | [.txt](til-andre-ai/rekruttering/197-kaffemoedet-og-opfoelgning.txt) |
| 198 | Fra kaffemøde til konsulentopgave | [SKILL.md](skills/fra-kaffemoede-til-opgave/SKILL.md) | [.txt](til-andre-ai/rekruttering/198-fra-kaffemoede-til-opgave.txt) |

### Smart Brevity (3)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 199 | Smart Brevity: format og genrer | [SKILL.md](skills/smart-brevity-grundformat/SKILL.md) | [.txt](til-andre-ai/smart-brevity/199-smart-brevity-grundformat.txt) |
| 200 | Smart Brevity: kriseopdatering | [SKILL.md](skills/smart-brevity-krisebesked/SKILL.md) | [.txt](til-andre-ai/smart-brevity/200-smart-brevity-krisebesked.txt) |
| 201 | Smart Brevity som husstil | [SKILL.md](skills/smart-brevity-husstil/SKILL.md) | [.txt](til-andre-ai/smart-brevity/201-smart-brevity-husstil.txt) |

### Mediemåling (11)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 202 | PR-KPI'er og måleramme | [SKILL.md](skills/pr-kpi-raamevaerk/SKILL.md) | [.txt](til-andre-ai/mediemaaling/202-pr-kpi-raamevaerk.txt) |
| 203 | Share of voice, prominens og spredning | [SKILL.md](skills/share-of-voice-og-prominens/SKILL.md) | [.txt](til-andre-ai/mediemaaling/203-share-of-voice-og-prominens.txt) |
| 204 | Tone, følelser og framing | [SKILL.md](skills/tone-og-framing/SKILL.md) | [.txt](til-andre-ai/mediemaaling/204-tone-og-framing.txt) |
| 205 | Budskabsgennemslag og talspersoner | [SKILL.md](skills/budskabsgennemslag/SKILL.md) | [.txt](til-andre-ai/mediemaaling/205-budskabsgennemslag.txt) |
| 206 | Temaer, dagsorden og ejerskab af emner | [SKILL.md](skills/temaer-og-dagsorden/SKILL.md) | [.txt](til-andre-ai/mediemaaling/206-temaer-og-dagsorden.txt) |
| 207 | Journalister og proaktiv presseindsats | [SKILL.md](skills/journalistanalyse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/207-journalistanalyse.txt) |
| 208 | Omdømmerisici i mediebilledet | [SKILL.md](skills/omdoemmerisici-i-medierne/SKILL.md) | [.txt](til-andre-ai/mediemaaling/208-omdoemmerisici-i-medierne.txt) |
| 209 | PR-effekt på trafik, søgning og AI-svar | [SKILL.md](skills/pr-trafik-og-soegning/SKILL.md) | [.txt](til-andre-ai/mediemaaling/209-pr-trafik-og-soegning.txt) |
| 210 | Engagement, indflydelse og tredjepartsvalidering | [SKILL.md](skills/engagement-og-indflydelse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/210-engagement-og-indflydelse.txt) |
| 211 | Narrativ hastighed og spredning | [SKILL.md](skills/narrativ-hastighed/SKILL.md) | [.txt](til-andre-ai/mediemaaling/211-narrativ-hastighed.txt) |
| 212 | Analysebrief til AI i måling | [SKILL.md](skills/analysebrief-til-maaling/SKILL.md) | [.txt](til-andre-ai/mediemaaling/212-analysebrief-til-maaling.txt) |

## Kilder og licens

Metoderne bygger på Copenhagen Review of Communications promptbiblioteker om kommunikation og krisekommunikation, på GCS Assist fra den britiske regeringskommunikation (Apache 2.0) og på inspiration fra Gudeas Complete Claude Guide for Comms. Al tekst er skrevet til biblioteket.

Udgivet under CC BY 4.0, se [LICENS.md](LICENS.md). De dele, der er tilpasset fra GCS Assist, er også under Apache 2.0, se [APACHE-2.0.txt](APACHE-2.0.txt).

Skills forbereder arbejdet. De er ikke juridisk rådgivning, og du står selv inde for det, du sender ud.
