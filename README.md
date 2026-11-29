# 210 AI-skills til kommunikationsfolk

210 færdige arbejdsmetoder på dansk til presse, krise, skrivning, strategi, intern kommunikation, Smart Brevity og mediemåling. De virker i Claude som skills og i ChatGPT, Microsoft 365 Copilot og Gemini som instruktioner.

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

### Presse og medier (26)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 9 | Morgenbrief fra medieklip | [SKILL.md](skills/morgenbrief/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/009-morgenbrief.txt) |
| 10 | Pressemeddelelse | [SKILL.md](skills/pressemeddelelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/010-pressemeddelelse.txt) |
| 11 | Pressekit og pressemateriale | [SKILL.md](skills/pressekit/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/011-pressekit.txt) |
| 12 | Journalistprofil og pitch | [SKILL.md](skills/journalist-pitch/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/012-journalist-pitch.txt) |
| 13 | Svar til journalister | [SKILL.md](skills/svar-til-journalist/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/013-svar-til-journalist.txt) |
| 14 | Forberedelse til interview og pressemøde | [SKILL.md](skills/interviewforberedelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/014-interviewforberedelse.txt) |
| 15 | Berigtigelse, genmæle og Pressenævnet | [SKILL.md](skills/genmaele-og-pressenaevn/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/015-genmaele-og-pressenaevn.txt) |
| 16 | Debatforberedelse og debatcoach | [SKILL.md](skills/debatforberedelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/016-debatforberedelse.txt) |
| 17 | Influencer- og skabersamarbejde | [SKILL.md](skills/influencersamarbejde/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/017-influencersamarbejde.txt) |
| 18 | Presseliste og medierelationer | [SKILL.md](skills/presseliste-og-relationer/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/018-presseliste-og-relationer.txt) |
| 19 | Teknisk briefing | [SKILL.md](skills/teknisk-briefing/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/019-teknisk-briefing.txt) |
| 20 | Investor- og aktionærkommunikation | [SKILL.md](skills/investorkommunikation/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/020-investorkommunikation.txt) |
| 21 | Talspersoner og talspersonsmatrix | [SKILL.md](skills/talspersoner/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/021-talspersoner.txt) |
| 22 | Medieanalyse af dækningen | [SKILL.md](skills/medieanalyse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/022-medieanalyse.txt) |
| 23 | Pressevagt og håndtering af henvendelser | [SKILL.md](skills/pressevagt/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/023-pressevagt.txt) |
| 24 | Internationale medier | [SKILL.md](skills/internationale-medier/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/024-internationale-medier.txt) |
| 25 | Pressebesøg og presseture | [SKILL.md](skills/pressebesoeg/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/025-pressebesoeg.txt) |
| 26 | Interviewforløbet fra henvendelse til opfølgning | [SKILL.md](skills/interviewforloeb/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/026-interviewforloeb.txt) |
| 27 | Spørgsmålsfælder, brobygning og afbrydelser | [SKILL.md](skills/spoergsmaalsfaelder-og-brobygning/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/027-spoergsmaalsfaelder-og-brobygning.txt) |
| 28 | Gæst i en podcast | [SKILL.md](skills/gaest-i-podcast/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/028-gaest-i-podcast.txt) |
| 29 | Interview der bliver til omtale | [SKILL.md](skills/interview-der-giver-omtale/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/029-interview-der-giver-omtale.txt) |
| 30 | Medieformater: tv, radio, video og telefon | [SKILL.md](skills/medieformater/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/030-medieformater.txt) |
| 31 | Evaluering af et interview | [SKILL.md](skills/interviewevaluering/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/031-interviewevaluering.txt) |
| 32 | Fageksperter som kilder i medierne | [SKILL.md](skills/fageksperter-som-kilder/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/032-fageksperter-som-kilder.txt) |
| 33 | Ekspertkommentar til dagens nyheder | [SKILL.md](skills/ekspertkommentar-til-nyheder/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/033-ekspertkommentar-til-nyheder.txt) |
| 34 | Briefing af presse og analytikere før lancering | [SKILL.md](skills/lanceringsbriefing/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/034-lanceringsbriefing.txt) |

### Krise (34)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 35 | Kriseplan (STOP eller 14 dele) | [SKILL.md](skills/kriseplan/SKILL.md) | [.txt](til-andre-ai/krise/035-kriseplan.txt) |
| 36 | Krisescenarier og holdingstatements | [SKILL.md](skills/krisescenarier/SKILL.md) | [.txt](til-andre-ai/krise/036-krisescenarier.txt) |
| 37 | Kriseudmelding og undskyldning | [SKILL.md](skills/kriseudmelding/SKILL.md) | [.txt](til-andre-ai/krise/037-kriseudmelding.txt) |
| 38 | De første 72 timer | [SKILL.md](skills/krise-72-timer/SKILL.md) | [.txt](til-andre-ai/krise/038-krise-72-timer.txt) |
| 39 | Shitstorm: vurdering og håndtering | [SKILL.md](skills/shitstorm/SKILL.md) | [.txt](til-andre-ai/krise/039-shitstorm.txt) |
| 40 | Svarregler og kommentarer | [SKILL.md](skills/svar-paa-sociale-medier/SKILL.md) | [.txt](til-andre-ai/krise/040-svar-paa-sociale-medier.txt) |
| 41 | Genopretning efter krise | [SKILL.md](skills/genopretning-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/041-genopretning-efter-krise.txt) |
| 42 | Kriseøvelser, evaluering og træning | [SKILL.md](skills/kriseoevelse-og-traening/SKILL.md) | [.txt](til-andre-ai/krise/042-kriseoevelse-og-traening.txt) |
| 43 | Krise-FAQ og chatbotsvar | [SKILL.md](skills/krise-faq/SKILL.md) | [.txt](til-andre-ai/krise/043-krise-faq.txt) |
| 44 | Talepunkter til kundeservice og frontlinje | [SKILL.md](skills/kundeservice-under-krise/SKILL.md) | [.txt](til-andre-ai/krise/044-kundeservice-under-krise.txt) |
| 45 | Kriseorganisation og standardprocedurer | [SKILL.md](skills/kriseorganisation/SKILL.md) | [.txt](til-andre-ai/krise/045-kriseorganisation.txt) |
| 46 | Medieovervågning og tidlig varsling | [SKILL.md](skills/tidlig-varsling/SKILL.md) | [.txt](til-andre-ai/krise/046-tidlig-varsling.txt) |
| 47 | Produkttilbagekaldelse | [SKILL.md](skills/produkttilbagekaldelse/SKILL.md) | [.txt](til-andre-ai/krise/047-produkttilbagekaldelse.txt) |
| 48 | Cyberangreb og datalæk | [SKILL.md](skills/cyberangreb-og-datalaek/SKILL.md) | [.txt](til-andre-ai/krise/048-cyberangreb-og-datalaek.txt) |
| 49 | Whistleblowersag og alvorlige anklager | [SKILL.md](skills/whistleblowersag/SKILL.md) | [.txt](til-andre-ai/krise/049-whistleblowersag.txt) |
| 50 | Boykot og aktivistkampagner | [SKILL.md](skills/boykot-og-aktivisme/SKILL.md) | [.txt](til-andre-ai/krise/050-boykot-og-aktivisme.txt) |
| 51 | Ulykke, dødsfald og alvorlige hændelser | [SKILL.md](skills/ulykke-og-alvorlig-haendelse/SKILL.md) | [.txt](til-andre-ai/krise/051-ulykke-og-alvorlig-haendelse.txt) |
| 52 | Ledelses- og personsager | [SKILL.md](skills/ledelsessag/SKILL.md) | [.txt](til-andre-ai/krise/052-ledelsessag.txt) |
| 53 | Rygter og misinformation | [SKILL.md](skills/rygter-og-misinformation/SKILL.md) | [.txt](til-andre-ai/krise/053-rygter-og-misinformation.txt) |
| 54 | Risikokommunikation | [SKILL.md](skills/risikokommunikation/SKILL.md) | [.txt](til-andre-ai/krise/054-risikokommunikation.txt) |
| 55 | Beredskabsanalyse | [SKILL.md](skills/beredskabsanalyse/SKILL.md) | [.txt](til-andre-ai/krise/055-beredskabsanalyse.txt) |
| 56 | Medarbejdere under en krise | [SKILL.md](skills/medarbejdermoede-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/056-medarbejdermoede-i-krise.txt) |
| 57 | Erklæringer om ansvar og forpligtelser | [SKILL.md](skills/erklaeringer-og-forpligtelser/SKILL.md) | [.txt](til-andre-ai/krise/057-erklaeringer-og-forpligtelser.txt) |
| 58 | Allierede og tredjepartsstemmer | [SKILL.md](skills/allierede-og-tredjepartsstemmer/SKILL.md) | [.txt](til-andre-ai/krise/058-allierede-og-tredjepartsstemmer.txt) |
| 59 | Økonomiske konsekvenser af en krise | [SKILL.md](skills/oekonomiske-konsekvenser/SKILL.md) | [.txt](til-andre-ai/krise/059-oekonomiske-konsekvenser.txt) |
| 60 | Brand og markedsføring under og efter krise | [SKILL.md](skills/brand-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/060-brand-efter-krise.txt) |
| 61 | Visuel krisekommunikation | [SKILL.md](skills/visuel-krisekommunikation/SKILL.md) | [.txt](til-andre-ai/krise/061-visuel-krisekommunikation.txt) |
| 62 | Casestudie af kriser | [SKILL.md](skills/casestudie-af-kriser/SKILL.md) | [.txt](til-andre-ai/krise/062-casestudie-af-kriser.txt) |
| 63 | Teknologi og værktøjer til krisekommunikation | [SKILL.md](skills/kriseteknologi/SKILL.md) | [.txt](til-andre-ai/krise/063-kriseteknologi.txt) |
| 64 | Krise i forsyningskæden | [SKILL.md](skills/forsyningskaede-krise/SKILL.md) | [.txt](til-andre-ai/krise/064-forsyningskaede-krise.txt) |
| 65 | Læk af interne oplysninger | [SKILL.md](skills/laek-af-interne-oplysninger/SKILL.md) | [.txt](til-andre-ai/krise/065-laek-af-interne-oplysninger.txt) |
| 66 | Dialog med myndigheder under en krise | [SKILL.md](skills/myndighedsdialog-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/066-myndighedsdialog-i-krise.txt) |
| 67 | Hurtigt kriseskema til de første 15 minutter | [SKILL.md](skills/hurtigt-kriseskema/SKILL.md) | [.txt](til-andre-ai/krise/067-hurtigt-kriseskema.txt) |
| 68 | Kronologi og tidslinje | [SKILL.md](skills/kronologi/SKILL.md) | [.txt](til-andre-ai/krise/068-kronologi.txt) |

### Skrivning og indhold (38)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 69 | Kronik og debatindlæg | [SKILL.md](skills/kronik-debatindlaeg/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/069-kronik-debatindlaeg.txt) |
| 70 | Redaktørens gennemgang | [SKILL.md](skills/redaktoer-gennemgang/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/070-redaktoer-gennemgang.txt) |
| 71 | Klarsprog og stilguide | [SKILL.md](skills/klarsprog-og-stilguide/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/071-klarsprog-og-stilguide.txt) |
| 72 | Tilgængelig og inkluderende kommunikation | [SKILL.md](skills/tilgaengelig-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/072-tilgaengelig-kommunikation.txt) |
| 73 | Rubrikker og overskrifter | [SKILL.md](skills/rubrikker-og-overskrifter/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/073-rubrikker-og-overskrifter.txt) |
| 74 | Nyhedsbrev | [SKILL.md](skills/nyhedsbrev/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/074-nyhedsbrev.txt) |
| 75 | Indholdskalender og kampagne på sociale medier | [SKILL.md](skills/indholdskalender/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/075-indholdskalender.txt) |
| 76 | Opslag til Instagram, Facebook, TikTok og Bluesky | [SKILL.md](skills/opslag-til-sociale-medier/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/076-opslag-til-sociale-medier.txt) |
| 77 | SEO, GEO og AI-synlighed | [SKILL.md](skills/seo-geo/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/077-seo-geo.txt) |
| 78 | Brand kontekst dokument til GEO | [SKILL.md](skills/brand-kontekstdokument/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/078-brand-kontekstdokument.txt) |
| 79 | Flersproget og tværkulturel kommunikation | [SKILL.md](skills/tvaerkulturel-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/079-tvaerkulturel-kommunikation.txt) |
| 80 | Organisationens fortælling og Om os | [SKILL.md](skills/organisationens-fortaelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/080-organisationens-fortaelling.txt) |
| 81 | Fagartikel og blogindlæg | [SKILL.md](skills/fagartikel-og-blog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/081-fagartikel-og-blog.txt) |
| 82 | Produkt- og servicetekster | [SKILL.md](skills/produkttekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/082-produkttekster.txt) |
| 83 | Ordliste og forklaring af fagbegreber | [SKILL.md](skills/ordliste/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/083-ordliste.txt) |
| 84 | Bæredygtighedskommunikation uden greenwashing | [SKILL.md](skills/baeredygtighedskommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/084-baeredygtighedskommunikation.txt) |
| 85 | Sammenfatning og resume | [SKILL.md](skills/sammenfatning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/085-sammenfatning.txt) |
| 86 | Event og konference | [SKILL.md](skills/event-og-konference/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/086-event-og-konference.txt) |
| 87 | Podcast: koncept og episoder | [SKILL.md](skills/podcast/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/087-podcast.txt) |
| 88 | Kundecase og referencehistorie | [SKILL.md](skills/kundecase/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/088-kundecase.txt) |
| 89 | Landingsside og kampagneside | [SKILL.md](skills/landingsside/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/089-landingsside.txt) |
| 90 | Hjemmesidetekster og webstruktur | [SKILL.md](skills/hjemmesidetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/090-hjemmesidetekster.txt) |
| 91 | Videomanuskript og drejebog | [SKILL.md](skills/videomanuskript/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/091-videomanuskript.txt) |
| 92 | Billedbrief, billedvalg og billedtekster | [SKILL.md](skills/billedbrief/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/092-billedbrief.txt) |
| 93 | Tal og grafer | [SKILL.md](skills/tal-og-grafer/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/093-tal-og-grafer.txt) |
| 94 | Driftsinformation og varsling af afbrud | [SKILL.md](skills/driftsinformation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/094-driftsinformation.txt) |
| 95 | Breve med dårlige nyheder | [SKILL.md](skills/breve-med-daarlige-nyheder/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/095-breve-med-daarlige-nyheder.txt) |
| 96 | Forskningsformidling | [SKILL.md](skills/forskningsformidling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/096-forskningsformidling.txt) |
| 97 | Fondsansøgning og projektbeskrivelse | [SKILL.md](skills/fondsansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/097-fondsansoegning.txt) |
| 98 | Storytelling | [SKILL.md](skills/storytelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/098-storytelling.txt) |
| 99 | Hvidbog og rapport | [SKILL.md](skills/hvidbog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/099-hvidbog.txt) |
| 100 | Prisansøgning og indstilling | [SKILL.md](skills/prisansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/100-prisansoegning.txt) |
| 101 | FAQ og hjælpetekster | [SKILL.md](skills/faq-og-hjaelpetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/101-faq-og-hjaelpetekster.txt) |
| 102 | Mailkampagne og mailforløb | [SKILL.md](skills/mailkampagne/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/102-mailkampagne.txt) |
| 103 | Annoncetekster | [SKILL.md](skills/annoncetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/103-annoncetekster.txt) |
| 104 | Brugerskabt indhold og konkurrencer | [SKILL.md](skills/brugerskabt-indhold/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/104-brugerskabt-indhold.txt) |
| 105 | Infografik | [SKILL.md](skills/infografik/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/105-infografik.txt) |
| 106 | Skriveråd: det rette ord, skriveblokering og korrektur | [SKILL.md](skills/skriveraad/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/106-skriveraad.txt) |

### LinkedIn (7)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 107 | LinkedIn-opslag | [SKILL.md](skills/linkedin-opslag/SKILL.md) | [.txt](til-andre-ai/linkedin/107-linkedin-opslag.txt) |
| 108 | Fra noter og møder til LinkedIn-opslag | [SKILL.md](skills/fra-noter-til-opslag/SKILL.md) | [.txt](til-andre-ai/linkedin/108-fra-noter-til-opslag.txt) |
| 109 | LinkedIn-karruseller | [SKILL.md](skills/linkedin-karrusel/SKILL.md) | [.txt](til-andre-ai/linkedin/109-linkedin-karrusel.txt) |
| 110 | LinkedIn-strategi for 90 dage | [SKILL.md](skills/linkedin-strategi/SKILL.md) | [.txt](til-andre-ai/linkedin/110-linkedin-strategi.txt) |
| 111 | Analyse af LinkedIn-data | [SKILL.md](skills/linkedin-dataanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/111-linkedin-dataanalyse.txt) |
| 112 | Konkurrentanalyse på LinkedIn | [SKILL.md](skills/linkedin-konkurrentanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/112-linkedin-konkurrentanalyse.txt) |
| 113 | Opslag med graf der beviser pointen | [SKILL.md](skills/opslag-med-bevis/SKILL.md) | [.txt](til-andre-ai/linkedin/113-opslag-med-bevis.txt) |

### Strategi og analyse (30)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 114 | Kommunikationsplan efter OASIS | [SKILL.md](skills/oasis-kommunikationsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/114-oasis-kommunikationsplan.txt) |
| 115 | Adfærdsanalyse med COM-B | [SKILL.md](skills/com-b-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/115-com-b-analyse.txt) |
| 116 | Målgrupper og personas | [SKILL.md](skills/personas/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/116-personas.txt) |
| 117 | Interessentanalyse og stakeholder mapping | [SKILL.md](skills/interessentanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/117-interessentanalyse.txt) |
| 118 | Budskabshus, narrativ og budskabstest | [SKILL.md](skills/budskabshus-og-narrativ/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/118-budskabshus-og-narrativ.txt) |
| 119 | Red team af plan eller kampagne | [SKILL.md](skills/red-team/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/119-red-team.txt) |
| 120 | Effektmåling og evaluering | [SKILL.md](skills/effektmaaling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/120-effektmaaling.txt) |
| 121 | Ledelsesrapport og dashboard | [SKILL.md](skills/ledelsesrapport/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/121-ledelsesrapport.txt) |
| 122 | Spørgeskema og fokusgruppe | [SKILL.md](skills/spoergeskema-fokusgruppe/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/122-spoergeskema-fokusgruppe.txt) |
| 123 | Idéudvikling | [SKILL.md](skills/ideudvikling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/123-ideudvikling.txt) |
| 124 | Budskabstilpasning til målgruppe, kanal og medie | [SKILL.md](skills/budskabstilpasning/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/124-budskabstilpasning.txt) |
| 125 | Kampagnetoolkit til partnere | [SKILL.md](skills/kampagnetoolkit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/125-kampagnetoolkit.txt) |
| 126 | Kommunikationsaudit | [SKILL.md](skills/kommunikationsaudit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/126-kommunikationsaudit.txt) |
| 127 | Kommunikationsstrategi for organisationen | [SKILL.md](skills/kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/127-kommunikationsstrategi.txt) |
| 128 | Brandplatform | [SKILL.md](skills/brandplatform/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/128-brandplatform.txt) |
| 129 | Kreativt brief til bureau og freelancere | [SKILL.md](skills/kreativt-brief/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/129-kreativt-brief.txt) |
| 130 | Udbud, valg og styring af bureau | [SKILL.md](skills/valg-af-bureau/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/130-valg-af-bureau.txt) |
| 131 | Dialog med NGO'er og interesseorganisationer | [SKILL.md](skills/dialog-med-kritiske-organisationer/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/131-dialog-med-kritiske-organisationer.txt) |
| 132 | Medlemskommunikation | [SKILL.md](skills/medlemskommunikation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/132-medlemskommunikation.txt) |
| 133 | Nabo- og lokalsamfundskommunikation | [SKILL.md](skills/naboinformation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/133-naboinformation.txt) |
| 134 | Kommunikation om nye regler og lovkrav | [SKILL.md](skills/nye-regler-og-lovkrav/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/134-nye-regler-og-lovkrav.txt) |
| 135 | Stillingtagen i samfundsdebatten | [SKILL.md](skills/stillingtagen-i-samfundsdebat/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/135-stillingtagen-i-samfundsdebat.txt) |
| 136 | Dilemmaanalyse til ledelsen | [SKILL.md](skills/dilemmaanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/136-dilemmaanalyse.txt) |
| 137 | Kommunikation til partnere og forhandlere | [SKILL.md](skills/partnerkommunikation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/137-partnerkommunikation.txt) |
| 138 | Retorisk analyse og overbevisende argumentation | [SKILL.md](skills/retorisk-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/138-retorisk-analyse.txt) |
| 139 | Stakeholderprofiler: forstå de primære | [SKILL.md](skills/stakeholderprofil/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/139-stakeholderprofil.txt) |
| 140 | Stakeholder-handlingsplan og tracker | [SKILL.md](skills/stakeholder-handlingsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/140-stakeholder-handlingsplan.txt) |
| 141 | Workshop i stakeholder management | [SKILL.md](skills/stakeholder-workshop/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/141-stakeholder-workshop.txt) |
| 142 | Nyt navn og ny identitet | [SKILL.md](skills/nyt-navn-og-identitet/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/142-nyt-navn-og-identitet.txt) |
| 143 | Fusion og opkøb: dag 1 og de første 100 dage | [SKILL.md](skills/fusion-og-opkoeb/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/143-fusion-og-opkoeb.txt) |

### Public affairs (12)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 144 | Screening af lovforslag og regulering | [SKILL.md](skills/lovgivningsscreening/SKILL.md) | [.txt](til-andre-ai/public-affairs/144-lovgivningsscreening.txt) |
| 145 | Analyse af modpartens argumenter | [SKILL.md](skills/modpartens-argumenter/SKILL.md) | [.txt](til-andre-ai/public-affairs/145-modpartens-argumenter.txt) |
| 146 | Høringssvar og politiknotat | [SKILL.md](skills/hoeringssvar/SKILL.md) | [.txt](til-andre-ai/public-affairs/146-hoeringssvar.txt) |
| 147 | Policy brief til embedsværket | [SKILL.md](skills/policy-brief/SKILL.md) | [.txt](til-andre-ai/public-affairs/147-policy-brief.txt) |
| 148 | Udkast til ændringsforslag og lovtekst | [SKILL.md](skills/aendringsforslag/SKILL.md) | [.txt](til-andre-ai/public-affairs/148-aendringsforslag.txt) |
| 149 | Kortlægning af ordførere og partier | [SKILL.md](skills/ordfoererkortlaegning/SKILL.md) | [.txt](til-andre-ai/public-affairs/149-ordfoererkortlaegning.txt) |
| 150 | Politisk timing og det politiske vindue | [SKILL.md](skills/politisk-timing/SKILL.md) | [.txt](til-andre-ai/public-affairs/150-politisk-timing.txt) |
| 151 | Uventede allierede og koalitioner | [SKILL.md](skills/uventede-allierede/SKILL.md) | [.txt](til-andre-ai/public-affairs/151-uventede-allierede.txt) |
| 152 | Møde med politikere og interessevaretagelse | [SKILL.md](skills/politisk-moede/SKILL.md) | [.txt](til-andre-ai/public-affairs/152-politisk-moede.txt) |
| 153 | Rollespil før ministermødet | [SKILL.md](skills/rollespil-ministermoede/SKILL.md) | [.txt](til-andre-ai/public-affairs/153-rollespil-ministermoede.txt) |
| 154 | Mødelog og opfølgning i public affairs | [SKILL.md](skills/moedelog-public-affairs/SKILL.md) | [.txt](til-andre-ai/public-affairs/154-moedelog-public-affairs.txt) |
| 155 | GEO for policyindhold | [SKILL.md](skills/geo-for-policyindhold/SKILL.md) | [.txt](til-andre-ai/public-affairs/155-geo-for-policyindhold.txt) |

### Budget (5)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 156 | Årshjul, budget og ressourceplan | [SKILL.md](skills/aarshjul-og-budget/SKILL.md) | [.txt](til-andre-ai/budget/156-aarshjul-og-budget.txt) |
| 157 | Budgetoplæg der får et ja | [SKILL.md](skills/budgetoplaeg/SKILL.md) | [.txt](til-andre-ai/budget/157-budgetoplaeg.txt) |
| 158 | Budgetprioritering: skær, beskyt og invester | [SKILL.md](skills/budgetprioritering/SKILL.md) | [.txt](til-andre-ai/budget/158-budgetprioritering.txt) |
| 159 | Dokumentér AI-gevinster i budgettet | [SKILL.md](skills/ai-gevinster-i-budgettet/SKILL.md) | [.txt](til-andre-ai/budget/159-ai-gevinster-i-budgettet.txt) |
| 160 | Budgetopfølgning og afvigelser | [SKILL.md](skills/budgetopfoelgning/SKILL.md) | [.txt](til-andre-ai/budget/160-budgetopfoelgning.txt) |

### Intern og ledelse (24)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 161 | Ledertale og talepunkter | [SKILL.md](skills/ledertale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/161-ledertale.txt) |
| 162 | Synlighedsplan og kommunikationsstrategi for CEO'en | [SKILL.md](skills/synlighedsplan-for-ceo/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/162-synlighedsplan-for-ceo.txt) |
| 163 | Ledelse og organisering af kommunikationsafdelingen | [SKILL.md](skills/ledelse-af-kommunikationsafdelingen/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/163-ledelse-af-kommunikationsafdelingen.txt) |
| 164 | Medarbejderbesked og lederkit | [SKILL.md](skills/medarbejderbesked-og-lederkit/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/164-medarbejderbesked-og-lederkit.txt) |
| 165 | Town hall, all hands og stormøder | [SKILL.md](skills/stormoeder-og-all-hands/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/165-stormoeder-og-all-hands.txt) |
| 166 | Opsamling og evaluering af town hall | [SKILL.md](skills/opsamling-paa-town-hall/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/166-opsamling-paa-town-hall.txt) |
| 167 | Forandringskommunikation | [SKILL.md](skills/forandringskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/167-forandringskommunikation.txt) |
| 168 | Briefing til direktion eller minister | [SKILL.md](skills/ledelsesbriefing/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/168-ledelsesbriefing.txt) |
| 169 | Kommunikation i en politisk styret organisation | [SKILL.md](skills/politisk-styret-organisation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/169-politisk-styret-organisation.txt) |
| 170 | Workshop, træning og facilitering | [SKILL.md](skills/workshop-og-traening/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/170-workshop-og-traening.txt) |
| 171 | Retningslinjer for sociale medier | [SKILL.md](skills/sociale-medier-politik/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/171-sociale-medier-politik.txt) |
| 172 | Årsrapport og forord | [SKILL.md](skills/aarsrapport/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/172-aarsrapport.txt) |
| 173 | Interne historier og portrætter | [SKILL.md](skills/interne-historier/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/173-interne-historier.txt) |
| 174 | Præsentation og oplæg | [SKILL.md](skills/praesentation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/174-praesentation.txt) |
| 175 | Ambassadørprogram | [SKILL.md](skills/ambassadoerprogram/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/175-ambassadoerprogram.txt) |
| 176 | Strategi for intern kommunikation | [SKILL.md](skills/intern-kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/176-intern-kommunikationsstrategi.txt) |
| 177 | Onboarding og velkomst af nye medarbejdere | [SKILL.md](skills/onboarding-kommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/177-onboarding-kommunikation.txt) |
| 178 | Ledermail og ledelsesbrev | [SKILL.md](skills/ledermail/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/178-ledermail.txt) |
| 179 | Aktindsigt i kommunikationsarbejdet | [SKILL.md](skills/aktindsigt/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/179-aktindsigt.txt) |
| 180 | Undervisningsforløb i kommunikation | [SKILL.md](skills/undervisningsforloeb/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/180-undervisningsforloeb.txt) |
| 181 | Intern orientering om medieomtale | [SKILL.md](skills/intern-orientering-om-medieomtale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/181-intern-orientering-om-medieomtale.txt) |
| 182 | Kommunikation til og fra bestyrelsen | [SKILL.md](skills/bestyrelseskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/182-bestyrelseskommunikation.txt) |
| 183 | Tillidsvalgte og fagforeninger | [SKILL.md](skills/tillidsvalgte-og-fagforeninger/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/183-tillidsvalgte-og-fagforeninger.txt) |
| 184 | Dagsorden og referat | [SKILL.md](skills/dagsorden-og-referat/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/184-dagsorden-og-referat.txt) |

### Rekruttering (12)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 185 | Jobopslag og rekruttering | [SKILL.md](skills/jobopslag/SKILL.md) | [.txt](til-andre-ai/rekruttering/185-jobopslag.txt) |
| 186 | Employer branding og arbejdsgiverløfte | [SKILL.md](skills/employer-branding/SKILL.md) | [.txt](til-andre-ai/rekruttering/186-employer-branding.txt) |
| 187 | Mandat og kravprofil for en kommunikationschef | [SKILL.md](skills/mandat-og-kravprofil/SKILL.md) | [.txt](til-andre-ai/rekruttering/187-mandat-og-kravprofil.txt) |
| 188 | Kandidatbrief | [SKILL.md](skills/kandidatbrief/SKILL.md) | [.txt](til-andre-ai/rekruttering/188-kandidatbrief.txt) |
| 189 | Rekrutteringsproces for kommunikationsledere | [SKILL.md](skills/rekrutteringsproces/SKILL.md) | [.txt](til-andre-ai/rekruttering/189-rekrutteringsproces.txt) |
| 190 | Samtaleguide og vurdering af kandidater | [SKILL.md](skills/samtaleguide-og-vurdering/SKILL.md) | [.txt](til-andre-ai/rekruttering/190-samtaleguide-og-vurdering.txt) |
| 191 | Afslag og tilbagemelding til kandidater | [SKILL.md](skills/afslag-og-tilbagemelding/SKILL.md) | [.txt](til-andre-ai/rekruttering/191-afslag-og-tilbagemelding.txt) |
| 192 | De første 100 dage og måned ni | [SKILL.md](skills/de-foerste-100-dage/SKILL.md) | [.txt](til-andre-ai/rekruttering/192-de-foerste-100-dage.txt) |
| 193 | Forberedelse til jobsamtalen | [SKILL.md](skills/forberedelse-til-jobsamtalen/SKILL.md) | [.txt](til-andre-ai/rekruttering/193-forberedelse-til-jobsamtalen.txt) |
| 194 | Plan for kaffemøder når du søger job | [SKILL.md](skills/kaffemoeder-plan/SKILL.md) | [.txt](til-andre-ai/rekruttering/194-kaffemoeder-plan.txt) |
| 195 | Kaffemødet og opfølgningen | [SKILL.md](skills/kaffemoedet-og-opfoelgning/SKILL.md) | [.txt](til-andre-ai/rekruttering/195-kaffemoedet-og-opfoelgning.txt) |
| 196 | Fra kaffemøde til konsulentopgave | [SKILL.md](skills/fra-kaffemoede-til-opgave/SKILL.md) | [.txt](til-andre-ai/rekruttering/196-fra-kaffemoede-til-opgave.txt) |

### Smart Brevity (3)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 197 | Smart Brevity: format og genrer | [SKILL.md](skills/smart-brevity-grundformat/SKILL.md) | [.txt](til-andre-ai/smart-brevity/197-smart-brevity-grundformat.txt) |
| 198 | Smart Brevity: kriseopdatering | [SKILL.md](skills/smart-brevity-krisebesked/SKILL.md) | [.txt](til-andre-ai/smart-brevity/198-smart-brevity-krisebesked.txt) |
| 199 | Smart Brevity som husstil | [SKILL.md](skills/smart-brevity-husstil/SKILL.md) | [.txt](til-andre-ai/smart-brevity/199-smart-brevity-husstil.txt) |

### Mediemåling (11)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 200 | PR-KPI'er og måleramme | [SKILL.md](skills/pr-kpi-raamevaerk/SKILL.md) | [.txt](til-andre-ai/mediemaaling/200-pr-kpi-raamevaerk.txt) |
| 201 | Share of voice, prominens og spredning | [SKILL.md](skills/share-of-voice-og-prominens/SKILL.md) | [.txt](til-andre-ai/mediemaaling/201-share-of-voice-og-prominens.txt) |
| 202 | Tone, følelser og framing | [SKILL.md](skills/tone-og-framing/SKILL.md) | [.txt](til-andre-ai/mediemaaling/202-tone-og-framing.txt) |
| 203 | Budskabsgennemslag og talspersoner | [SKILL.md](skills/budskabsgennemslag/SKILL.md) | [.txt](til-andre-ai/mediemaaling/203-budskabsgennemslag.txt) |
| 204 | Temaer, dagsorden og ejerskab af emner | [SKILL.md](skills/temaer-og-dagsorden/SKILL.md) | [.txt](til-andre-ai/mediemaaling/204-temaer-og-dagsorden.txt) |
| 205 | Journalister og proaktiv presseindsats | [SKILL.md](skills/journalistanalyse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/205-journalistanalyse.txt) |
| 206 | Omdømmerisici i mediebilledet | [SKILL.md](skills/omdoemmerisici-i-medierne/SKILL.md) | [.txt](til-andre-ai/mediemaaling/206-omdoemmerisici-i-medierne.txt) |
| 207 | PR-effekt på trafik, søgning og AI-svar | [SKILL.md](skills/pr-trafik-og-soegning/SKILL.md) | [.txt](til-andre-ai/mediemaaling/207-pr-trafik-og-soegning.txt) |
| 208 | Engagement, indflydelse og tredjepartsvalidering | [SKILL.md](skills/engagement-og-indflydelse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/208-engagement-og-indflydelse.txt) |
| 209 | Narrativ hastighed og spredning | [SKILL.md](skills/narrativ-hastighed/SKILL.md) | [.txt](til-andre-ai/mediemaaling/209-narrativ-hastighed.txt) |
| 210 | Analysebrief til AI i måling | [SKILL.md](skills/analysebrief-til-maaling/SKILL.md) | [.txt](til-andre-ai/mediemaaling/210-analysebrief-til-maaling.txt) |

## Kilder og licens

Metoderne bygger på Copenhagen Review of Communications promptbiblioteker om kommunikation og krisekommunikation, på GCS Assist fra den britiske regeringskommunikation (Apache 2.0) og på inspiration fra Gudeas Complete Claude Guide for Comms. Al tekst er skrevet til biblioteket.

Udgivet under CC BY 4.0, se [LICENS.md](LICENS.md). De dele, der er tilpasset fra GCS Assist, er også under Apache 2.0, se [APACHE-2.0.txt](APACHE-2.0.txt).

Skills forbereder arbejdet. De er ikke juridisk rådgivning, og du står selv inde for det, du sender ud.
