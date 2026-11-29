# 195 AI-skills til kommunikationsfolk

195 færdige arbejdsmetoder på dansk til presse, krise, skrivning, strategi, intern kommunikation, Smart Brevity og mediemåling. De virker i Claude som skills og i ChatGPT, Microsoft 365 Copilot og Gemini som instruktioner.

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

### Fundament (7)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 1 | Opsætning af projekt for kommunikationsteamet | [SKILL.md](skills/projekt-opsaetning/SKILL.md) | [.txt](til-andre-ai/fundament/001-projekt-opsaetning.txt) |
| 2 | Faktatjek af udkast | [SKILL.md](skills/faktatjek/SKILL.md) | [.txt](til-andre-ai/fundament/002-faktatjek.txt) |
| 3 | Afrensning af AI-sprog | [SKILL.md](skills/afrens-ai-sprog/SKILL.md) | [.txt](til-andre-ai/fundament/003-afrens-ai-sprog.txt) |
| 4 | AI-retningslinjer for kommunikationsteamet | [SKILL.md](skills/ai-retningslinjer/SKILL.md) | [.txt](til-andre-ai/fundament/004-ai-retningslinjer.txt) |
| 5 | Jura i kommunikation: tjekliste | [SKILL.md](skills/jura-i-kommunikation/SKILL.md) | [.txt](til-andre-ai/fundament/005-jura-i-kommunikation.txt) |
| 6 | Tone of voice og skrivestilsguide | [SKILL.md](skills/tone-of-voice-guide/SKILL.md) | [.txt](til-andre-ai/fundament/006-tone-of-voice-guide.txt) |
| 7 | Research af et nyt emne | [SKILL.md](skills/research-af-nyt-emne/SKILL.md) | [.txt](til-andre-ai/fundament/007-research-af-nyt-emne.txt) |

### Presse og medier (26)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 8 | Morgenbrief fra medieklip | [SKILL.md](skills/morgenbrief/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/008-morgenbrief.txt) |
| 9 | Pressemeddelelse | [SKILL.md](skills/pressemeddelelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/009-pressemeddelelse.txt) |
| 10 | Pressekit og pressemateriale | [SKILL.md](skills/pressekit/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/010-pressekit.txt) |
| 11 | Journalistprofil og pitch | [SKILL.md](skills/journalist-pitch/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/011-journalist-pitch.txt) |
| 12 | Svar til journalister | [SKILL.md](skills/svar-til-journalist/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/012-svar-til-journalist.txt) |
| 13 | Forberedelse til interview og pressemøde | [SKILL.md](skills/interviewforberedelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/013-interviewforberedelse.txt) |
| 14 | Berigtigelse, genmæle og Pressenævnet | [SKILL.md](skills/genmaele-og-pressenaevn/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/014-genmaele-og-pressenaevn.txt) |
| 15 | Debatforberedelse og debatcoach | [SKILL.md](skills/debatforberedelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/015-debatforberedelse.txt) |
| 16 | Influencer- og skabersamarbejde | [SKILL.md](skills/influencersamarbejde/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/016-influencersamarbejde.txt) |
| 17 | Presseliste og medierelationer | [SKILL.md](skills/presseliste-og-relationer/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/017-presseliste-og-relationer.txt) |
| 18 | Teknisk briefing | [SKILL.md](skills/teknisk-briefing/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/018-teknisk-briefing.txt) |
| 19 | Investor- og aktionærkommunikation | [SKILL.md](skills/investorkommunikation/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/019-investorkommunikation.txt) |
| 20 | Talspersoner og talspersonsmatrix | [SKILL.md](skills/talspersoner/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/020-talspersoner.txt) |
| 21 | Medieanalyse af dækningen | [SKILL.md](skills/medieanalyse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/021-medieanalyse.txt) |
| 22 | Pressevagt og håndtering af henvendelser | [SKILL.md](skills/pressevagt/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/022-pressevagt.txt) |
| 23 | Internationale medier | [SKILL.md](skills/internationale-medier/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/023-internationale-medier.txt) |
| 24 | Pressebesøg og presseture | [SKILL.md](skills/pressebesoeg/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/024-pressebesoeg.txt) |
| 25 | Interviewforløbet fra henvendelse til opfølgning | [SKILL.md](skills/interviewforloeb/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/025-interviewforloeb.txt) |
| 26 | Spørgsmålsfælder, brobygning og afbrydelser | [SKILL.md](skills/spoergsmaalsfaelder-og-brobygning/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/026-spoergsmaalsfaelder-og-brobygning.txt) |
| 27 | Gæst i en podcast | [SKILL.md](skills/gaest-i-podcast/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/027-gaest-i-podcast.txt) |
| 28 | Interview der bliver til omtale | [SKILL.md](skills/interview-der-giver-omtale/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/028-interview-der-giver-omtale.txt) |
| 29 | Medieformater: tv, radio, video og telefon | [SKILL.md](skills/medieformater/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/029-medieformater.txt) |
| 30 | Evaluering af et interview | [SKILL.md](skills/interviewevaluering/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/030-interviewevaluering.txt) |
| 31 | Fageksperter som kilder i medierne | [SKILL.md](skills/fageksperter-som-kilder/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/031-fageksperter-som-kilder.txt) |
| 32 | Ekspertkommentar til dagens nyheder | [SKILL.md](skills/ekspertkommentar-til-nyheder/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/032-ekspertkommentar-til-nyheder.txt) |
| 33 | Briefing af presse og analytikere før lancering | [SKILL.md](skills/lanceringsbriefing/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/033-lanceringsbriefing.txt) |

### Krise (34)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 34 | Kriseplan (STOP eller 14 dele) | [SKILL.md](skills/kriseplan/SKILL.md) | [.txt](til-andre-ai/krise/034-kriseplan.txt) |
| 35 | Krisescenarier og holdingstatements | [SKILL.md](skills/krisescenarier/SKILL.md) | [.txt](til-andre-ai/krise/035-krisescenarier.txt) |
| 36 | Kriseudmelding og undskyldning | [SKILL.md](skills/kriseudmelding/SKILL.md) | [.txt](til-andre-ai/krise/036-kriseudmelding.txt) |
| 37 | De første 72 timer | [SKILL.md](skills/krise-72-timer/SKILL.md) | [.txt](til-andre-ai/krise/037-krise-72-timer.txt) |
| 38 | Shitstorm: vurdering og håndtering | [SKILL.md](skills/shitstorm/SKILL.md) | [.txt](til-andre-ai/krise/038-shitstorm.txt) |
| 39 | Svarregler og kommentarer | [SKILL.md](skills/svar-paa-sociale-medier/SKILL.md) | [.txt](til-andre-ai/krise/039-svar-paa-sociale-medier.txt) |
| 40 | Genopretning efter krise | [SKILL.md](skills/genopretning-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/040-genopretning-efter-krise.txt) |
| 41 | Kriseøvelser, evaluering og træning | [SKILL.md](skills/kriseoevelse-og-traening/SKILL.md) | [.txt](til-andre-ai/krise/041-kriseoevelse-og-traening.txt) |
| 42 | Krise-FAQ og chatbotsvar | [SKILL.md](skills/krise-faq/SKILL.md) | [.txt](til-andre-ai/krise/042-krise-faq.txt) |
| 43 | Talepunkter til kundeservice og frontlinje | [SKILL.md](skills/kundeservice-under-krise/SKILL.md) | [.txt](til-andre-ai/krise/043-kundeservice-under-krise.txt) |
| 44 | Kriseorganisation og standardprocedurer | [SKILL.md](skills/kriseorganisation/SKILL.md) | [.txt](til-andre-ai/krise/044-kriseorganisation.txt) |
| 45 | Medieovervågning og tidlig varsling | [SKILL.md](skills/tidlig-varsling/SKILL.md) | [.txt](til-andre-ai/krise/045-tidlig-varsling.txt) |
| 46 | Produkttilbagekaldelse | [SKILL.md](skills/produkttilbagekaldelse/SKILL.md) | [.txt](til-andre-ai/krise/046-produkttilbagekaldelse.txt) |
| 47 | Cyberangreb og datalæk | [SKILL.md](skills/cyberangreb-og-datalaek/SKILL.md) | [.txt](til-andre-ai/krise/047-cyberangreb-og-datalaek.txt) |
| 48 | Whistleblowersag og alvorlige anklager | [SKILL.md](skills/whistleblowersag/SKILL.md) | [.txt](til-andre-ai/krise/048-whistleblowersag.txt) |
| 49 | Boykot og aktivistkampagner | [SKILL.md](skills/boykot-og-aktivisme/SKILL.md) | [.txt](til-andre-ai/krise/049-boykot-og-aktivisme.txt) |
| 50 | Ulykke, dødsfald og alvorlige hændelser | [SKILL.md](skills/ulykke-og-alvorlig-haendelse/SKILL.md) | [.txt](til-andre-ai/krise/050-ulykke-og-alvorlig-haendelse.txt) |
| 51 | Ledelses- og personsager | [SKILL.md](skills/ledelsessag/SKILL.md) | [.txt](til-andre-ai/krise/051-ledelsessag.txt) |
| 52 | Rygter og misinformation | [SKILL.md](skills/rygter-og-misinformation/SKILL.md) | [.txt](til-andre-ai/krise/052-rygter-og-misinformation.txt) |
| 53 | Risikokommunikation | [SKILL.md](skills/risikokommunikation/SKILL.md) | [.txt](til-andre-ai/krise/053-risikokommunikation.txt) |
| 54 | Beredskabsanalyse | [SKILL.md](skills/beredskabsanalyse/SKILL.md) | [.txt](til-andre-ai/krise/054-beredskabsanalyse.txt) |
| 55 | Medarbejdere under en krise | [SKILL.md](skills/medarbejdermoede-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/055-medarbejdermoede-i-krise.txt) |
| 56 | Erklæringer om ansvar og forpligtelser | [SKILL.md](skills/erklaeringer-og-forpligtelser/SKILL.md) | [.txt](til-andre-ai/krise/056-erklaeringer-og-forpligtelser.txt) |
| 57 | Allierede og tredjepartsstemmer | [SKILL.md](skills/allierede-og-tredjepartsstemmer/SKILL.md) | [.txt](til-andre-ai/krise/057-allierede-og-tredjepartsstemmer.txt) |
| 58 | Økonomiske konsekvenser af en krise | [SKILL.md](skills/oekonomiske-konsekvenser/SKILL.md) | [.txt](til-andre-ai/krise/058-oekonomiske-konsekvenser.txt) |
| 59 | Brand og markedsføring under og efter krise | [SKILL.md](skills/brand-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/059-brand-efter-krise.txt) |
| 60 | Visuel krisekommunikation | [SKILL.md](skills/visuel-krisekommunikation/SKILL.md) | [.txt](til-andre-ai/krise/060-visuel-krisekommunikation.txt) |
| 61 | Casestudie af kriser | [SKILL.md](skills/casestudie-af-kriser/SKILL.md) | [.txt](til-andre-ai/krise/061-casestudie-af-kriser.txt) |
| 62 | Teknologi og værktøjer til krisekommunikation | [SKILL.md](skills/kriseteknologi/SKILL.md) | [.txt](til-andre-ai/krise/062-kriseteknologi.txt) |
| 63 | Krise i forsyningskæden | [SKILL.md](skills/forsyningskaede-krise/SKILL.md) | [.txt](til-andre-ai/krise/063-forsyningskaede-krise.txt) |
| 64 | Læk af interne oplysninger | [SKILL.md](skills/laek-af-interne-oplysninger/SKILL.md) | [.txt](til-andre-ai/krise/064-laek-af-interne-oplysninger.txt) |
| 65 | Dialog med myndigheder under en krise | [SKILL.md](skills/myndighedsdialog-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/065-myndighedsdialog-i-krise.txt) |
| 66 | Hurtigt kriseskema til de første 15 minutter | [SKILL.md](skills/hurtigt-kriseskema/SKILL.md) | [.txt](til-andre-ai/krise/066-hurtigt-kriseskema.txt) |
| 67 | Kronologi og tidslinje | [SKILL.md](skills/kronologi/SKILL.md) | [.txt](til-andre-ai/krise/067-kronologi.txt) |

### Skrivning og indhold (38)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 68 | Kronik og debatindlæg | [SKILL.md](skills/kronik-debatindlaeg/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/068-kronik-debatindlaeg.txt) |
| 69 | Redaktørens gennemgang | [SKILL.md](skills/redaktoer-gennemgang/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/069-redaktoer-gennemgang.txt) |
| 70 | Klarsprog og stilguide | [SKILL.md](skills/klarsprog-og-stilguide/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/070-klarsprog-og-stilguide.txt) |
| 71 | Tilgængelig og inkluderende kommunikation | [SKILL.md](skills/tilgaengelig-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/071-tilgaengelig-kommunikation.txt) |
| 72 | Rubrikker og overskrifter | [SKILL.md](skills/rubrikker-og-overskrifter/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/072-rubrikker-og-overskrifter.txt) |
| 73 | Nyhedsbrev | [SKILL.md](skills/nyhedsbrev/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/073-nyhedsbrev.txt) |
| 74 | Indholdskalender og kampagne på sociale medier | [SKILL.md](skills/indholdskalender/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/074-indholdskalender.txt) |
| 75 | Opslag til Instagram, Facebook, TikTok og Bluesky | [SKILL.md](skills/opslag-til-sociale-medier/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/075-opslag-til-sociale-medier.txt) |
| 76 | SEO, GEO og AI-synlighed | [SKILL.md](skills/seo-geo/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/076-seo-geo.txt) |
| 77 | Brand kontekst dokument til GEO | [SKILL.md](skills/brand-kontekstdokument/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/077-brand-kontekstdokument.txt) |
| 78 | Flersproget og tværkulturel kommunikation | [SKILL.md](skills/tvaerkulturel-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/078-tvaerkulturel-kommunikation.txt) |
| 79 | Organisationens fortælling og Om os | [SKILL.md](skills/organisationens-fortaelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/079-organisationens-fortaelling.txt) |
| 80 | Fagartikel og blogindlæg | [SKILL.md](skills/fagartikel-og-blog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/080-fagartikel-og-blog.txt) |
| 81 | Produkt- og servicetekster | [SKILL.md](skills/produkttekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/081-produkttekster.txt) |
| 82 | Ordliste og forklaring af fagbegreber | [SKILL.md](skills/ordliste/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/082-ordliste.txt) |
| 83 | Bæredygtighedskommunikation uden greenwashing | [SKILL.md](skills/baeredygtighedskommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/083-baeredygtighedskommunikation.txt) |
| 84 | Sammenfatning og resume | [SKILL.md](skills/sammenfatning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/084-sammenfatning.txt) |
| 85 | Event og konference | [SKILL.md](skills/event-og-konference/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/085-event-og-konference.txt) |
| 86 | Podcast: koncept og episoder | [SKILL.md](skills/podcast/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/086-podcast.txt) |
| 87 | Kundecase og referencehistorie | [SKILL.md](skills/kundecase/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/087-kundecase.txt) |
| 88 | Landingsside og kampagneside | [SKILL.md](skills/landingsside/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/088-landingsside.txt) |
| 89 | Hjemmesidetekster og webstruktur | [SKILL.md](skills/hjemmesidetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/089-hjemmesidetekster.txt) |
| 90 | Videomanuskript og drejebog | [SKILL.md](skills/videomanuskript/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/090-videomanuskript.txt) |
| 91 | Billedbrief, billedvalg og billedtekster | [SKILL.md](skills/billedbrief/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/091-billedbrief.txt) |
| 92 | Tal og grafer | [SKILL.md](skills/tal-og-grafer/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/092-tal-og-grafer.txt) |
| 93 | Driftsinformation og varsling af afbrud | [SKILL.md](skills/driftsinformation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/093-driftsinformation.txt) |
| 94 | Breve med dårlige nyheder | [SKILL.md](skills/breve-med-daarlige-nyheder/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/094-breve-med-daarlige-nyheder.txt) |
| 95 | Forskningsformidling | [SKILL.md](skills/forskningsformidling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/095-forskningsformidling.txt) |
| 96 | Fondsansøgning og projektbeskrivelse | [SKILL.md](skills/fondsansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/096-fondsansoegning.txt) |
| 97 | Storytelling | [SKILL.md](skills/storytelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/097-storytelling.txt) |
| 98 | Hvidbog og rapport | [SKILL.md](skills/hvidbog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/098-hvidbog.txt) |
| 99 | Prisansøgning og indstilling | [SKILL.md](skills/prisansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/099-prisansoegning.txt) |
| 100 | FAQ og hjælpetekster | [SKILL.md](skills/faq-og-hjaelpetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/100-faq-og-hjaelpetekster.txt) |
| 101 | Mailkampagne og mailforløb | [SKILL.md](skills/mailkampagne/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/101-mailkampagne.txt) |
| 102 | Annoncetekster | [SKILL.md](skills/annoncetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/102-annoncetekster.txt) |
| 103 | Brugerskabt indhold og konkurrencer | [SKILL.md](skills/brugerskabt-indhold/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/103-brugerskabt-indhold.txt) |
| 104 | Infografik | [SKILL.md](skills/infografik/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/104-infografik.txt) |
| 105 | Skriveråd: det rette ord, skriveblokering og korrektur | [SKILL.md](skills/skriveraad/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/105-skriveraad.txt) |

### LinkedIn (7)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 106 | LinkedIn-opslag | [SKILL.md](skills/linkedin-opslag/SKILL.md) | [.txt](til-andre-ai/linkedin/106-linkedin-opslag.txt) |
| 107 | Fra noter og møder til LinkedIn-opslag | [SKILL.md](skills/fra-noter-til-opslag/SKILL.md) | [.txt](til-andre-ai/linkedin/107-fra-noter-til-opslag.txt) |
| 108 | LinkedIn-karruseller | [SKILL.md](skills/linkedin-karrusel/SKILL.md) | [.txt](til-andre-ai/linkedin/108-linkedin-karrusel.txt) |
| 109 | LinkedIn-strategi for 90 dage | [SKILL.md](skills/linkedin-strategi/SKILL.md) | [.txt](til-andre-ai/linkedin/109-linkedin-strategi.txt) |
| 110 | Analyse af LinkedIn-data | [SKILL.md](skills/linkedin-dataanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/110-linkedin-dataanalyse.txt) |
| 111 | Konkurrentanalyse på LinkedIn | [SKILL.md](skills/linkedin-konkurrentanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/111-linkedin-konkurrentanalyse.txt) |
| 112 | Opslag med graf der beviser pointen | [SKILL.md](skills/opslag-med-bevis/SKILL.md) | [.txt](til-andre-ai/linkedin/112-opslag-med-bevis.txt) |

### Strategi og analyse (28)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 113 | Kommunikationsplan efter OASIS | [SKILL.md](skills/oasis-kommunikationsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/113-oasis-kommunikationsplan.txt) |
| 114 | Adfærdsanalyse med COM-B | [SKILL.md](skills/com-b-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/114-com-b-analyse.txt) |
| 115 | Målgrupper og personas | [SKILL.md](skills/personas/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/115-personas.txt) |
| 116 | Interessentanalyse og stakeholder mapping | [SKILL.md](skills/interessentanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/116-interessentanalyse.txt) |
| 117 | Budskabshus, narrativ og budskabstest | [SKILL.md](skills/budskabshus-og-narrativ/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/117-budskabshus-og-narrativ.txt) |
| 118 | Red team af plan eller kampagne | [SKILL.md](skills/red-team/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/118-red-team.txt) |
| 119 | Effektmåling og evaluering | [SKILL.md](skills/effektmaaling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/119-effektmaaling.txt) |
| 120 | Ledelsesrapport og dashboard | [SKILL.md](skills/ledelsesrapport/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/120-ledelsesrapport.txt) |
| 121 | Spørgeskema og fokusgruppe | [SKILL.md](skills/spoergeskema-fokusgruppe/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/121-spoergeskema-fokusgruppe.txt) |
| 122 | Idéudvikling | [SKILL.md](skills/ideudvikling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/122-ideudvikling.txt) |
| 123 | Budskabstilpasning til målgruppe, kanal og medie | [SKILL.md](skills/budskabstilpasning/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/123-budskabstilpasning.txt) |
| 124 | Kampagnetoolkit til partnere | [SKILL.md](skills/kampagnetoolkit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/124-kampagnetoolkit.txt) |
| 125 | Kommunikationsaudit | [SKILL.md](skills/kommunikationsaudit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/125-kommunikationsaudit.txt) |
| 126 | Kommunikationsstrategi for organisationen | [SKILL.md](skills/kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/126-kommunikationsstrategi.txt) |
| 127 | Kreativt brief til bureau og freelancere | [SKILL.md](skills/kreativt-brief/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/127-kreativt-brief.txt) |
| 128 | Udbud, valg og styring af bureau | [SKILL.md](skills/valg-af-bureau/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/128-valg-af-bureau.txt) |
| 129 | Dialog med NGO'er og interesseorganisationer | [SKILL.md](skills/dialog-med-kritiske-organisationer/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/129-dialog-med-kritiske-organisationer.txt) |
| 130 | Møde med politikere og interessevaretagelse | [SKILL.md](skills/politisk-moede/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/130-politisk-moede.txt) |
| 131 | Nabo- og lokalsamfundskommunikation | [SKILL.md](skills/naboinformation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/131-naboinformation.txt) |
| 132 | Kommunikation om nye regler og lovkrav | [SKILL.md](skills/nye-regler-og-lovkrav/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/132-nye-regler-og-lovkrav.txt) |
| 133 | Stillingtagen i samfundsdebatten | [SKILL.md](skills/stillingtagen-i-samfundsdebat/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/133-stillingtagen-i-samfundsdebat.txt) |
| 134 | Dilemmaanalyse til ledelsen | [SKILL.md](skills/dilemmaanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/134-dilemmaanalyse.txt) |
| 135 | Kommunikation til partnere og forhandlere | [SKILL.md](skills/partnerkommunikation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/135-partnerkommunikation.txt) |
| 136 | Retorisk analyse og overbevisende argumentation | [SKILL.md](skills/retorisk-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/136-retorisk-analyse.txt) |
| 137 | Stakeholderprofiler: forstå de primære | [SKILL.md](skills/stakeholderprofil/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/137-stakeholderprofil.txt) |
| 138 | Stakeholder-handlingsplan og tracker | [SKILL.md](skills/stakeholder-handlingsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/138-stakeholder-handlingsplan.txt) |
| 139 | Workshop i stakeholder management | [SKILL.md](skills/stakeholder-workshop/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/139-stakeholder-workshop.txt) |
| 140 | Nyt navn og ny identitet | [SKILL.md](skills/nyt-navn-og-identitet/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/140-nyt-navn-og-identitet.txt) |

### Budget (5)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 141 | Årshjul, budget og ressourceplan | [SKILL.md](skills/aarshjul-og-budget/SKILL.md) | [.txt](til-andre-ai/budget/141-aarshjul-og-budget.txt) |
| 142 | Budgetoplæg der får et ja | [SKILL.md](skills/budgetoplaeg/SKILL.md) | [.txt](til-andre-ai/budget/142-budgetoplaeg.txt) |
| 143 | Budgetprioritering: skær, beskyt og invester | [SKILL.md](skills/budgetprioritering/SKILL.md) | [.txt](til-andre-ai/budget/143-budgetprioritering.txt) |
| 144 | Dokumentér AI-gevinster i budgettet | [SKILL.md](skills/ai-gevinster-i-budgettet/SKILL.md) | [.txt](til-andre-ai/budget/144-ai-gevinster-i-budgettet.txt) |
| 145 | Budgetopfølgning og afvigelser | [SKILL.md](skills/budgetopfoelgning/SKILL.md) | [.txt](til-andre-ai/budget/145-budgetopfoelgning.txt) |

### Intern og ledelse (24)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 146 | Ledertale og talepunkter | [SKILL.md](skills/ledertale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/146-ledertale.txt) |
| 147 | Synlighedsplan og kommunikationsstrategi for CEO'en | [SKILL.md](skills/synlighedsplan-for-ceo/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/147-synlighedsplan-for-ceo.txt) |
| 148 | Ledelse og organisering af kommunikationsafdelingen | [SKILL.md](skills/ledelse-af-kommunikationsafdelingen/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/148-ledelse-af-kommunikationsafdelingen.txt) |
| 149 | Medarbejderbesked og lederkit | [SKILL.md](skills/medarbejderbesked-og-lederkit/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/149-medarbejderbesked-og-lederkit.txt) |
| 150 | Town hall, all hands og stormøder | [SKILL.md](skills/stormoeder-og-all-hands/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/150-stormoeder-og-all-hands.txt) |
| 151 | Opsamling og evaluering af town hall | [SKILL.md](skills/opsamling-paa-town-hall/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/151-opsamling-paa-town-hall.txt) |
| 152 | Forandringskommunikation | [SKILL.md](skills/forandringskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/152-forandringskommunikation.txt) |
| 153 | Briefing til direktion eller minister | [SKILL.md](skills/ledelsesbriefing/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/153-ledelsesbriefing.txt) |
| 154 | Høringssvar og politiknotat | [SKILL.md](skills/hoeringssvar/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/154-hoeringssvar.txt) |
| 155 | Workshop, træning og facilitering | [SKILL.md](skills/workshop-og-traening/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/155-workshop-og-traening.txt) |
| 156 | Retningslinjer for sociale medier | [SKILL.md](skills/sociale-medier-politik/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/156-sociale-medier-politik.txt) |
| 157 | Årsrapport og forord | [SKILL.md](skills/aarsrapport/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/157-aarsrapport.txt) |
| 158 | Interne historier og portrætter | [SKILL.md](skills/interne-historier/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/158-interne-historier.txt) |
| 159 | Præsentation og oplæg | [SKILL.md](skills/praesentation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/159-praesentation.txt) |
| 160 | Ambassadørprogram | [SKILL.md](skills/ambassadoerprogram/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/160-ambassadoerprogram.txt) |
| 161 | Strategi for intern kommunikation | [SKILL.md](skills/intern-kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/161-intern-kommunikationsstrategi.txt) |
| 162 | Onboarding og velkomst af nye medarbejdere | [SKILL.md](skills/onboarding-kommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/162-onboarding-kommunikation.txt) |
| 163 | Ledermail og ledelsesbrev | [SKILL.md](skills/ledermail/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/163-ledermail.txt) |
| 164 | Aktindsigt i kommunikationsarbejdet | [SKILL.md](skills/aktindsigt/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/164-aktindsigt.txt) |
| 165 | Undervisningsforløb i kommunikation | [SKILL.md](skills/undervisningsforloeb/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/165-undervisningsforloeb.txt) |
| 166 | Intern orientering om medieomtale | [SKILL.md](skills/intern-orientering-om-medieomtale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/166-intern-orientering-om-medieomtale.txt) |
| 167 | Kommunikation til og fra bestyrelsen | [SKILL.md](skills/bestyrelseskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/167-bestyrelseskommunikation.txt) |
| 168 | Tillidsvalgte og fagforeninger | [SKILL.md](skills/tillidsvalgte-og-fagforeninger/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/168-tillidsvalgte-og-fagforeninger.txt) |
| 169 | Dagsorden og referat | [SKILL.md](skills/dagsorden-og-referat/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/169-dagsorden-og-referat.txt) |

### Rekruttering (12)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 170 | Jobopslag og rekruttering | [SKILL.md](skills/jobopslag/SKILL.md) | [.txt](til-andre-ai/rekruttering/170-jobopslag.txt) |
| 171 | Employer branding og arbejdsgiverløfte | [SKILL.md](skills/employer-branding/SKILL.md) | [.txt](til-andre-ai/rekruttering/171-employer-branding.txt) |
| 172 | Mandat og kravprofil for en kommunikationschef | [SKILL.md](skills/mandat-og-kravprofil/SKILL.md) | [.txt](til-andre-ai/rekruttering/172-mandat-og-kravprofil.txt) |
| 173 | Kandidatbrief | [SKILL.md](skills/kandidatbrief/SKILL.md) | [.txt](til-andre-ai/rekruttering/173-kandidatbrief.txt) |
| 174 | Rekrutteringsproces for kommunikationsledere | [SKILL.md](skills/rekrutteringsproces/SKILL.md) | [.txt](til-andre-ai/rekruttering/174-rekrutteringsproces.txt) |
| 175 | Samtaleguide og vurdering af kandidater | [SKILL.md](skills/samtaleguide-og-vurdering/SKILL.md) | [.txt](til-andre-ai/rekruttering/175-samtaleguide-og-vurdering.txt) |
| 176 | Afslag og tilbagemelding til kandidater | [SKILL.md](skills/afslag-og-tilbagemelding/SKILL.md) | [.txt](til-andre-ai/rekruttering/176-afslag-og-tilbagemelding.txt) |
| 177 | De første 100 dage og måned ni | [SKILL.md](skills/de-foerste-100-dage/SKILL.md) | [.txt](til-andre-ai/rekruttering/177-de-foerste-100-dage.txt) |
| 178 | Forberedelse til jobsamtalen | [SKILL.md](skills/forberedelse-til-jobsamtalen/SKILL.md) | [.txt](til-andre-ai/rekruttering/178-forberedelse-til-jobsamtalen.txt) |
| 179 | Plan for kaffemøder når du søger job | [SKILL.md](skills/kaffemoeder-plan/SKILL.md) | [.txt](til-andre-ai/rekruttering/179-kaffemoeder-plan.txt) |
| 180 | Kaffemødet og opfølgningen | [SKILL.md](skills/kaffemoedet-og-opfoelgning/SKILL.md) | [.txt](til-andre-ai/rekruttering/180-kaffemoedet-og-opfoelgning.txt) |
| 181 | Fra kaffemøde til konsulentopgave | [SKILL.md](skills/fra-kaffemoede-til-opgave/SKILL.md) | [.txt](til-andre-ai/rekruttering/181-fra-kaffemoede-til-opgave.txt) |

### Smart Brevity (3)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 182 | Smart Brevity: format og genrer | [SKILL.md](skills/smart-brevity-grundformat/SKILL.md) | [.txt](til-andre-ai/smart-brevity/182-smart-brevity-grundformat.txt) |
| 183 | Smart Brevity: kriseopdatering | [SKILL.md](skills/smart-brevity-krisebesked/SKILL.md) | [.txt](til-andre-ai/smart-brevity/183-smart-brevity-krisebesked.txt) |
| 184 | Smart Brevity som husstil | [SKILL.md](skills/smart-brevity-husstil/SKILL.md) | [.txt](til-andre-ai/smart-brevity/184-smart-brevity-husstil.txt) |

### Mediemåling (11)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 185 | PR-KPI'er og måleramme | [SKILL.md](skills/pr-kpi-raamevaerk/SKILL.md) | [.txt](til-andre-ai/mediemaaling/185-pr-kpi-raamevaerk.txt) |
| 186 | Share of voice, prominens og spredning | [SKILL.md](skills/share-of-voice-og-prominens/SKILL.md) | [.txt](til-andre-ai/mediemaaling/186-share-of-voice-og-prominens.txt) |
| 187 | Tone, følelser og framing | [SKILL.md](skills/tone-og-framing/SKILL.md) | [.txt](til-andre-ai/mediemaaling/187-tone-og-framing.txt) |
| 188 | Budskabsgennemslag og talspersoner | [SKILL.md](skills/budskabsgennemslag/SKILL.md) | [.txt](til-andre-ai/mediemaaling/188-budskabsgennemslag.txt) |
| 189 | Temaer, dagsorden og ejerskab af emner | [SKILL.md](skills/temaer-og-dagsorden/SKILL.md) | [.txt](til-andre-ai/mediemaaling/189-temaer-og-dagsorden.txt) |
| 190 | Journalister og proaktiv presseindsats | [SKILL.md](skills/journalistanalyse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/190-journalistanalyse.txt) |
| 191 | Omdømmerisici i mediebilledet | [SKILL.md](skills/omdoemmerisici-i-medierne/SKILL.md) | [.txt](til-andre-ai/mediemaaling/191-omdoemmerisici-i-medierne.txt) |
| 192 | PR-effekt på trafik, søgning og AI-svar | [SKILL.md](skills/pr-trafik-og-soegning/SKILL.md) | [.txt](til-andre-ai/mediemaaling/192-pr-trafik-og-soegning.txt) |
| 193 | Engagement, indflydelse og tredjepartsvalidering | [SKILL.md](skills/engagement-og-indflydelse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/193-engagement-og-indflydelse.txt) |
| 194 | Narrativ hastighed og spredning | [SKILL.md](skills/narrativ-hastighed/SKILL.md) | [.txt](til-andre-ai/mediemaaling/194-narrativ-hastighed.txt) |
| 195 | Analysebrief til AI i måling | [SKILL.md](skills/analysebrief-til-maaling/SKILL.md) | [.txt](til-andre-ai/mediemaaling/195-analysebrief-til-maaling.txt) |

## Kilder og licens

Metoderne bygger på Copenhagen Review of Communications promptbiblioteker om kommunikation og krisekommunikation, på GCS Assist fra den britiske regeringskommunikation (Apache 2.0) og på inspiration fra Gudeas Complete Claude Guide for Comms. Al tekst er skrevet til biblioteket.

Udgivet under CC BY 4.0, se [LICENS.md](LICENS.md). De dele, der er tilpasset fra GCS Assist, er også under Apache 2.0, se [APACHE-2.0.txt](APACHE-2.0.txt).

Skills forbereder arbejdet. De er ikke juridisk rådgivning, og du står selv inde for det, du sender ud.
