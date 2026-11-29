# 171 AI-skills til kommunikationsfolk

171 færdige arbejdsmetoder på dansk til presse, krise, skrivning, strategi, intern kommunikation, Smart Brevity og mediemåling. De virker i Claude som skills og i ChatGPT, Microsoft 365 Copilot og Gemini som instruktioner.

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

### Fundament (6)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 1 | Opsætning af projekt for kommunikationsteamet | [SKILL.md](skills/projekt-opsaetning/SKILL.md) | [.txt](til-andre-ai/fundament/001-projekt-opsaetning.txt) |
| 2 | Faktatjek af udkast | [SKILL.md](skills/faktatjek/SKILL.md) | [.txt](til-andre-ai/fundament/002-faktatjek.txt) |
| 3 | Afrensning af AI-sprog | [SKILL.md](skills/afrens-ai-sprog/SKILL.md) | [.txt](til-andre-ai/fundament/003-afrens-ai-sprog.txt) |
| 4 | AI-retningslinjer for kommunikationsteamet | [SKILL.md](skills/ai-retningslinjer/SKILL.md) | [.txt](til-andre-ai/fundament/004-ai-retningslinjer.txt) |
| 5 | Tone of voice og skrivestilsguide | [SKILL.md](skills/tone-of-voice-guide/SKILL.md) | [.txt](til-andre-ai/fundament/005-tone-of-voice-guide.txt) |
| 6 | Research af et nyt emne | [SKILL.md](skills/research-af-nyt-emne/SKILL.md) | [.txt](til-andre-ai/fundament/006-research-af-nyt-emne.txt) |

### Presse og medier (26)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 7 | Morgenbrief fra medieklip | [SKILL.md](skills/morgenbrief/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/007-morgenbrief.txt) |
| 8 | Pressemeddelelse | [SKILL.md](skills/pressemeddelelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/008-pressemeddelelse.txt) |
| 9 | Pressekit og pressemateriale | [SKILL.md](skills/pressekit/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/009-pressekit.txt) |
| 10 | Journalistprofil og pitch | [SKILL.md](skills/journalist-pitch/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/010-journalist-pitch.txt) |
| 11 | Svar til journalister | [SKILL.md](skills/svar-til-journalist/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/011-svar-til-journalist.txt) |
| 12 | Forberedelse til interview og pressemøde | [SKILL.md](skills/interviewforberedelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/012-interviewforberedelse.txt) |
| 13 | Berigtigelse, genmæle og Pressenævnet | [SKILL.md](skills/genmaele-og-pressenaevn/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/013-genmaele-og-pressenaevn.txt) |
| 14 | Debatforberedelse og debatcoach | [SKILL.md](skills/debatforberedelse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/014-debatforberedelse.txt) |
| 15 | Influencer- og skabersamarbejde | [SKILL.md](skills/influencersamarbejde/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/015-influencersamarbejde.txt) |
| 16 | Presseliste og medierelationer | [SKILL.md](skills/presseliste-og-relationer/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/016-presseliste-og-relationer.txt) |
| 17 | Teknisk briefing | [SKILL.md](skills/teknisk-briefing/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/017-teknisk-briefing.txt) |
| 18 | Investor- og aktionærkommunikation | [SKILL.md](skills/investorkommunikation/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/018-investorkommunikation.txt) |
| 19 | Talspersoner og talspersonsmatrix | [SKILL.md](skills/talspersoner/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/019-talspersoner.txt) |
| 20 | Medieanalyse af dækningen | [SKILL.md](skills/medieanalyse/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/020-medieanalyse.txt) |
| 21 | Pressevagt og håndtering af henvendelser | [SKILL.md](skills/pressevagt/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/021-pressevagt.txt) |
| 22 | Internationale medier | [SKILL.md](skills/internationale-medier/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/022-internationale-medier.txt) |
| 23 | Pressebesøg og presseture | [SKILL.md](skills/pressebesoeg/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/023-pressebesoeg.txt) |
| 24 | Interviewforløbet fra henvendelse til opfølgning | [SKILL.md](skills/interviewforloeb/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/024-interviewforloeb.txt) |
| 25 | Spørgsmålsfælder, brobygning og afbrydelser | [SKILL.md](skills/spoergsmaalsfaelder-og-brobygning/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/025-spoergsmaalsfaelder-og-brobygning.txt) |
| 26 | Gæst i en podcast | [SKILL.md](skills/gaest-i-podcast/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/026-gaest-i-podcast.txt) |
| 27 | Interview der bliver til omtale | [SKILL.md](skills/interview-der-giver-omtale/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/027-interview-der-giver-omtale.txt) |
| 28 | Medieformater: tv, radio, video og telefon | [SKILL.md](skills/medieformater/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/028-medieformater.txt) |
| 29 | Evaluering af et interview | [SKILL.md](skills/interviewevaluering/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/029-interviewevaluering.txt) |
| 30 | Fageksperter som kilder i medierne | [SKILL.md](skills/fageksperter-som-kilder/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/030-fageksperter-som-kilder.txt) |
| 31 | Ekspertkommentar til dagens nyheder | [SKILL.md](skills/ekspertkommentar-til-nyheder/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/031-ekspertkommentar-til-nyheder.txt) |
| 32 | Briefing af presse og analytikere før lancering | [SKILL.md](skills/lanceringsbriefing/SKILL.md) | [.txt](til-andre-ai/presse-og-medier/032-lanceringsbriefing.txt) |

### Krise (34)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 33 | Kriseplan (STOP eller 14 dele) | [SKILL.md](skills/kriseplan/SKILL.md) | [.txt](til-andre-ai/krise/033-kriseplan.txt) |
| 34 | Krisescenarier og holdingstatements | [SKILL.md](skills/krisescenarier/SKILL.md) | [.txt](til-andre-ai/krise/034-krisescenarier.txt) |
| 35 | Kriseudmelding og undskyldning | [SKILL.md](skills/kriseudmelding/SKILL.md) | [.txt](til-andre-ai/krise/035-kriseudmelding.txt) |
| 36 | De første 72 timer | [SKILL.md](skills/krise-72-timer/SKILL.md) | [.txt](til-andre-ai/krise/036-krise-72-timer.txt) |
| 37 | Shitstorm: vurdering og håndtering | [SKILL.md](skills/shitstorm/SKILL.md) | [.txt](til-andre-ai/krise/037-shitstorm.txt) |
| 38 | Svarregler og kommentarer | [SKILL.md](skills/svar-paa-sociale-medier/SKILL.md) | [.txt](til-andre-ai/krise/038-svar-paa-sociale-medier.txt) |
| 39 | Genopretning efter krise | [SKILL.md](skills/genopretning-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/039-genopretning-efter-krise.txt) |
| 40 | Kriseøvelser, evaluering og træning | [SKILL.md](skills/kriseoevelse-og-traening/SKILL.md) | [.txt](til-andre-ai/krise/040-kriseoevelse-og-traening.txt) |
| 41 | Krise-FAQ og chatbotsvar | [SKILL.md](skills/krise-faq/SKILL.md) | [.txt](til-andre-ai/krise/041-krise-faq.txt) |
| 42 | Talepunkter til kundeservice og frontlinje | [SKILL.md](skills/kundeservice-under-krise/SKILL.md) | [.txt](til-andre-ai/krise/042-kundeservice-under-krise.txt) |
| 43 | Kriseorganisation og standardprocedurer | [SKILL.md](skills/kriseorganisation/SKILL.md) | [.txt](til-andre-ai/krise/043-kriseorganisation.txt) |
| 44 | Medieovervågning og tidlig varsling | [SKILL.md](skills/tidlig-varsling/SKILL.md) | [.txt](til-andre-ai/krise/044-tidlig-varsling.txt) |
| 45 | Produkttilbagekaldelse | [SKILL.md](skills/produkttilbagekaldelse/SKILL.md) | [.txt](til-andre-ai/krise/045-produkttilbagekaldelse.txt) |
| 46 | Cyberangreb og datalæk | [SKILL.md](skills/cyberangreb-og-datalaek/SKILL.md) | [.txt](til-andre-ai/krise/046-cyberangreb-og-datalaek.txt) |
| 47 | Whistleblowersag og alvorlige anklager | [SKILL.md](skills/whistleblowersag/SKILL.md) | [.txt](til-andre-ai/krise/047-whistleblowersag.txt) |
| 48 | Boykot og aktivistkampagner | [SKILL.md](skills/boykot-og-aktivisme/SKILL.md) | [.txt](til-andre-ai/krise/048-boykot-og-aktivisme.txt) |
| 49 | Ulykke, dødsfald og alvorlige hændelser | [SKILL.md](skills/ulykke-og-alvorlig-haendelse/SKILL.md) | [.txt](til-andre-ai/krise/049-ulykke-og-alvorlig-haendelse.txt) |
| 50 | Ledelses- og personsager | [SKILL.md](skills/ledelsessag/SKILL.md) | [.txt](til-andre-ai/krise/050-ledelsessag.txt) |
| 51 | Rygter og misinformation | [SKILL.md](skills/rygter-og-misinformation/SKILL.md) | [.txt](til-andre-ai/krise/051-rygter-og-misinformation.txt) |
| 52 | Risikokommunikation | [SKILL.md](skills/risikokommunikation/SKILL.md) | [.txt](til-andre-ai/krise/052-risikokommunikation.txt) |
| 53 | Beredskabsanalyse | [SKILL.md](skills/beredskabsanalyse/SKILL.md) | [.txt](til-andre-ai/krise/053-beredskabsanalyse.txt) |
| 54 | Medarbejdere under en krise | [SKILL.md](skills/medarbejdermoede-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/054-medarbejdermoede-i-krise.txt) |
| 55 | Erklæringer om ansvar og forpligtelser | [SKILL.md](skills/erklaeringer-og-forpligtelser/SKILL.md) | [.txt](til-andre-ai/krise/055-erklaeringer-og-forpligtelser.txt) |
| 56 | Allierede og tredjepartsstemmer | [SKILL.md](skills/allierede-og-tredjepartsstemmer/SKILL.md) | [.txt](til-andre-ai/krise/056-allierede-og-tredjepartsstemmer.txt) |
| 57 | Økonomiske konsekvenser af en krise | [SKILL.md](skills/oekonomiske-konsekvenser/SKILL.md) | [.txt](til-andre-ai/krise/057-oekonomiske-konsekvenser.txt) |
| 58 | Brand og markedsføring under og efter krise | [SKILL.md](skills/brand-efter-krise/SKILL.md) | [.txt](til-andre-ai/krise/058-brand-efter-krise.txt) |
| 59 | Visuel krisekommunikation | [SKILL.md](skills/visuel-krisekommunikation/SKILL.md) | [.txt](til-andre-ai/krise/059-visuel-krisekommunikation.txt) |
| 60 | Casestudie af kriser | [SKILL.md](skills/casestudie-af-kriser/SKILL.md) | [.txt](til-andre-ai/krise/060-casestudie-af-kriser.txt) |
| 61 | Teknologi og værktøjer til krisekommunikation | [SKILL.md](skills/kriseteknologi/SKILL.md) | [.txt](til-andre-ai/krise/061-kriseteknologi.txt) |
| 62 | Krise i forsyningskæden | [SKILL.md](skills/forsyningskaede-krise/SKILL.md) | [.txt](til-andre-ai/krise/062-forsyningskaede-krise.txt) |
| 63 | Læk af interne oplysninger | [SKILL.md](skills/laek-af-interne-oplysninger/SKILL.md) | [.txt](til-andre-ai/krise/063-laek-af-interne-oplysninger.txt) |
| 64 | Dialog med myndigheder under en krise | [SKILL.md](skills/myndighedsdialog-i-krise/SKILL.md) | [.txt](til-andre-ai/krise/064-myndighedsdialog-i-krise.txt) |
| 65 | Hurtigt kriseskema til de første 15 minutter | [SKILL.md](skills/hurtigt-kriseskema/SKILL.md) | [.txt](til-andre-ai/krise/065-hurtigt-kriseskema.txt) |
| 66 | Kronologi og tidslinje | [SKILL.md](skills/kronologi/SKILL.md) | [.txt](til-andre-ai/krise/066-kronologi.txt) |

### Skrivning og indhold (36)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 67 | Kronik og debatindlæg | [SKILL.md](skills/kronik-debatindlaeg/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/067-kronik-debatindlaeg.txt) |
| 68 | Redaktørens gennemgang | [SKILL.md](skills/redaktoer-gennemgang/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/068-redaktoer-gennemgang.txt) |
| 69 | Klarsprog og stilguide | [SKILL.md](skills/klarsprog-og-stilguide/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/069-klarsprog-og-stilguide.txt) |
| 70 | Tilgængelig og inkluderende kommunikation | [SKILL.md](skills/tilgaengelig-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/070-tilgaengelig-kommunikation.txt) |
| 71 | Rubrikker og overskrifter | [SKILL.md](skills/rubrikker-og-overskrifter/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/071-rubrikker-og-overskrifter.txt) |
| 72 | Nyhedsbrev | [SKILL.md](skills/nyhedsbrev/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/072-nyhedsbrev.txt) |
| 73 | Indholdskalender og kampagne på sociale medier | [SKILL.md](skills/indholdskalender/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/073-indholdskalender.txt) |
| 74 | SEO, GEO og AI-synlighed | [SKILL.md](skills/seo-geo/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/074-seo-geo.txt) |
| 75 | Flersproget og tværkulturel kommunikation | [SKILL.md](skills/tvaerkulturel-kommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/075-tvaerkulturel-kommunikation.txt) |
| 76 | Organisationens fortælling og Om os | [SKILL.md](skills/organisationens-fortaelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/076-organisationens-fortaelling.txt) |
| 77 | Fagartikel og blogindlæg | [SKILL.md](skills/fagartikel-og-blog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/077-fagartikel-og-blog.txt) |
| 78 | Produkt- og servicetekster | [SKILL.md](skills/produkttekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/078-produkttekster.txt) |
| 79 | Ordliste og forklaring af fagbegreber | [SKILL.md](skills/ordliste/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/079-ordliste.txt) |
| 80 | Bæredygtighedskommunikation uden greenwashing | [SKILL.md](skills/baeredygtighedskommunikation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/080-baeredygtighedskommunikation.txt) |
| 81 | Sammenfatning og resume | [SKILL.md](skills/sammenfatning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/081-sammenfatning.txt) |
| 82 | Event og konference | [SKILL.md](skills/event-og-konference/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/082-event-og-konference.txt) |
| 83 | Podcast: koncept og episoder | [SKILL.md](skills/podcast/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/083-podcast.txt) |
| 84 | Kundecase og referencehistorie | [SKILL.md](skills/kundecase/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/084-kundecase.txt) |
| 85 | Landingsside og kampagneside | [SKILL.md](skills/landingsside/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/085-landingsside.txt) |
| 86 | Hjemmesidetekster og webstruktur | [SKILL.md](skills/hjemmesidetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/086-hjemmesidetekster.txt) |
| 87 | Videomanuskript og drejebog | [SKILL.md](skills/videomanuskript/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/087-videomanuskript.txt) |
| 88 | Billedbrief, billedvalg og billedtekster | [SKILL.md](skills/billedbrief/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/088-billedbrief.txt) |
| 89 | Tal og grafer | [SKILL.md](skills/tal-og-grafer/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/089-tal-og-grafer.txt) |
| 90 | Driftsinformation og varsling af afbrud | [SKILL.md](skills/driftsinformation/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/090-driftsinformation.txt) |
| 91 | Breve med dårlige nyheder | [SKILL.md](skills/breve-med-daarlige-nyheder/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/091-breve-med-daarlige-nyheder.txt) |
| 92 | Forskningsformidling | [SKILL.md](skills/forskningsformidling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/092-forskningsformidling.txt) |
| 93 | Fondsansøgning og projektbeskrivelse | [SKILL.md](skills/fondsansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/093-fondsansoegning.txt) |
| 94 | Storytelling | [SKILL.md](skills/storytelling/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/094-storytelling.txt) |
| 95 | Hvidbog og rapport | [SKILL.md](skills/hvidbog/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/095-hvidbog.txt) |
| 96 | Prisansøgning og indstilling | [SKILL.md](skills/prisansoegning/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/096-prisansoegning.txt) |
| 97 | FAQ og hjælpetekster | [SKILL.md](skills/faq-og-hjaelpetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/097-faq-og-hjaelpetekster.txt) |
| 98 | Mailkampagne og mailforløb | [SKILL.md](skills/mailkampagne/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/098-mailkampagne.txt) |
| 99 | Annoncetekster | [SKILL.md](skills/annoncetekster/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/099-annoncetekster.txt) |
| 100 | Brugerskabt indhold og konkurrencer | [SKILL.md](skills/brugerskabt-indhold/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/100-brugerskabt-indhold.txt) |
| 101 | Infografik | [SKILL.md](skills/infografik/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/101-infografik.txt) |
| 102 | Skriveråd: det rette ord, skriveblokering og korrektur | [SKILL.md](skills/skriveraad/SKILL.md) | [.txt](til-andre-ai/skrivning-og-indhold/102-skriveraad.txt) |

### LinkedIn (7)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 103 | LinkedIn-opslag | [SKILL.md](skills/linkedin-opslag/SKILL.md) | [.txt](til-andre-ai/linkedin/103-linkedin-opslag.txt) |
| 104 | Fra noter og møder til LinkedIn-opslag | [SKILL.md](skills/fra-noter-til-opslag/SKILL.md) | [.txt](til-andre-ai/linkedin/104-fra-noter-til-opslag.txt) |
| 105 | LinkedIn-karruseller | [SKILL.md](skills/linkedin-karrusel/SKILL.md) | [.txt](til-andre-ai/linkedin/105-linkedin-karrusel.txt) |
| 106 | LinkedIn-strategi for 90 dage | [SKILL.md](skills/linkedin-strategi/SKILL.md) | [.txt](til-andre-ai/linkedin/106-linkedin-strategi.txt) |
| 107 | Analyse af LinkedIn-data | [SKILL.md](skills/linkedin-dataanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/107-linkedin-dataanalyse.txt) |
| 108 | Konkurrentanalyse på LinkedIn | [SKILL.md](skills/linkedin-konkurrentanalyse/SKILL.md) | [.txt](til-andre-ai/linkedin/108-linkedin-konkurrentanalyse.txt) |
| 109 | Opslag med graf der beviser pointen | [SKILL.md](skills/opslag-med-bevis/SKILL.md) | [.txt](til-andre-ai/linkedin/109-opslag-med-bevis.txt) |

### Strategi og analyse (27)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 110 | Kommunikationsplan efter OASIS | [SKILL.md](skills/oasis-kommunikationsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/110-oasis-kommunikationsplan.txt) |
| 111 | Adfærdsanalyse med COM-B | [SKILL.md](skills/com-b-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/111-com-b-analyse.txt) |
| 112 | Målgrupper og personas | [SKILL.md](skills/personas/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/112-personas.txt) |
| 113 | Interessentanalyse og stakeholder mapping | [SKILL.md](skills/interessentanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/113-interessentanalyse.txt) |
| 114 | Budskabshus, narrativ og budskabstest | [SKILL.md](skills/budskabshus-og-narrativ/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/114-budskabshus-og-narrativ.txt) |
| 115 | Red team af plan eller kampagne | [SKILL.md](skills/red-team/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/115-red-team.txt) |
| 116 | Effektmåling og evaluering | [SKILL.md](skills/effektmaaling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/116-effektmaaling.txt) |
| 117 | Ledelsesrapport og dashboard | [SKILL.md](skills/ledelsesrapport/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/117-ledelsesrapport.txt) |
| 118 | Spørgeskema og fokusgruppe | [SKILL.md](skills/spoergeskema-fokusgruppe/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/118-spoergeskema-fokusgruppe.txt) |
| 119 | Idéudvikling | [SKILL.md](skills/ideudvikling/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/119-ideudvikling.txt) |
| 120 | Budskabstilpasning til målgruppe, kanal og medie | [SKILL.md](skills/budskabstilpasning/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/120-budskabstilpasning.txt) |
| 121 | Kampagnetoolkit til partnere | [SKILL.md](skills/kampagnetoolkit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/121-kampagnetoolkit.txt) |
| 122 | Kommunikationsaudit | [SKILL.md](skills/kommunikationsaudit/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/122-kommunikationsaudit.txt) |
| 123 | Kommunikationsstrategi for organisationen | [SKILL.md](skills/kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/123-kommunikationsstrategi.txt) |
| 124 | Kreativt brief til bureau og freelancere | [SKILL.md](skills/kreativt-brief/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/124-kreativt-brief.txt) |
| 125 | Dialog med NGO'er og interesseorganisationer | [SKILL.md](skills/dialog-med-kritiske-organisationer/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/125-dialog-med-kritiske-organisationer.txt) |
| 126 | Møde med politikere og interessevaretagelse | [SKILL.md](skills/politisk-moede/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/126-politisk-moede.txt) |
| 127 | Nabo- og lokalsamfundskommunikation | [SKILL.md](skills/naboinformation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/127-naboinformation.txt) |
| 128 | Kommunikation om nye regler og lovkrav | [SKILL.md](skills/nye-regler-og-lovkrav/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/128-nye-regler-og-lovkrav.txt) |
| 129 | Stillingtagen i samfundsdebatten | [SKILL.md](skills/stillingtagen-i-samfundsdebat/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/129-stillingtagen-i-samfundsdebat.txt) |
| 130 | Dilemmaanalyse til ledelsen | [SKILL.md](skills/dilemmaanalyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/130-dilemmaanalyse.txt) |
| 131 | Kommunikation til partnere og forhandlere | [SKILL.md](skills/partnerkommunikation/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/131-partnerkommunikation.txt) |
| 132 | Retorisk analyse og overbevisende argumentation | [SKILL.md](skills/retorisk-analyse/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/132-retorisk-analyse.txt) |
| 133 | Stakeholderprofiler: forstå de primære | [SKILL.md](skills/stakeholderprofil/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/133-stakeholderprofil.txt) |
| 134 | Stakeholder-handlingsplan og tracker | [SKILL.md](skills/stakeholder-handlingsplan/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/134-stakeholder-handlingsplan.txt) |
| 135 | Workshop i stakeholder management | [SKILL.md](skills/stakeholder-workshop/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/135-stakeholder-workshop.txt) |
| 136 | Nyt navn og ny identitet | [SKILL.md](skills/nyt-navn-og-identitet/SKILL.md) | [.txt](til-andre-ai/strategi-og-analyse/136-nyt-navn-og-identitet.txt) |

### Intern og ledelse (21)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 137 | Ledertale og talepunkter | [SKILL.md](skills/ledertale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/137-ledertale.txt) |
| 138 | Medarbejderbesked og lederkit | [SKILL.md](skills/medarbejderbesked-og-lederkit/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/138-medarbejderbesked-og-lederkit.txt) |
| 139 | Forandringskommunikation | [SKILL.md](skills/forandringskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/139-forandringskommunikation.txt) |
| 140 | Briefing til direktion eller minister | [SKILL.md](skills/ledelsesbriefing/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/140-ledelsesbriefing.txt) |
| 141 | Høringssvar og politiknotat | [SKILL.md](skills/hoeringssvar/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/141-hoeringssvar.txt) |
| 142 | Workshop, træning og facilitering | [SKILL.md](skills/workshop-og-traening/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/142-workshop-og-traening.txt) |
| 143 | Jobopslag og rekruttering | [SKILL.md](skills/jobopslag/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/143-jobopslag.txt) |
| 144 | Retningslinjer for sociale medier | [SKILL.md](skills/sociale-medier-politik/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/144-sociale-medier-politik.txt) |
| 145 | Årsrapport og forord | [SKILL.md](skills/aarsrapport/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/145-aarsrapport.txt) |
| 146 | Interne historier og portrætter | [SKILL.md](skills/interne-historier/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/146-interne-historier.txt) |
| 147 | Præsentation og oplæg | [SKILL.md](skills/praesentation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/147-praesentation.txt) |
| 148 | Ambassadørprogram | [SKILL.md](skills/ambassadoerprogram/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/148-ambassadoerprogram.txt) |
| 149 | Strategi for intern kommunikation | [SKILL.md](skills/intern-kommunikationsstrategi/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/149-intern-kommunikationsstrategi.txt) |
| 150 | Onboarding og velkomst af nye medarbejdere | [SKILL.md](skills/onboarding-kommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/150-onboarding-kommunikation.txt) |
| 151 | Ledermail og ledelsesbrev | [SKILL.md](skills/ledermail/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/151-ledermail.txt) |
| 152 | Aktindsigt i kommunikationsarbejdet | [SKILL.md](skills/aktindsigt/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/152-aktindsigt.txt) |
| 153 | Undervisningsforløb i kommunikation | [SKILL.md](skills/undervisningsforloeb/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/153-undervisningsforloeb.txt) |
| 154 | Intern orientering om medieomtale | [SKILL.md](skills/intern-orientering-om-medieomtale/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/154-intern-orientering-om-medieomtale.txt) |
| 155 | Kommunikation til og fra bestyrelsen | [SKILL.md](skills/bestyrelseskommunikation/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/155-bestyrelseskommunikation.txt) |
| 156 | Tillidsvalgte og fagforeninger | [SKILL.md](skills/tillidsvalgte-og-fagforeninger/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/156-tillidsvalgte-og-fagforeninger.txt) |
| 157 | Dagsorden og referat | [SKILL.md](skills/dagsorden-og-referat/SKILL.md) | [.txt](til-andre-ai/intern-og-ledelse/157-dagsorden-og-referat.txt) |

### Smart Brevity (3)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 158 | Smart Brevity: format og genrer | [SKILL.md](skills/smart-brevity-grundformat/SKILL.md) | [.txt](til-andre-ai/smart-brevity/158-smart-brevity-grundformat.txt) |
| 159 | Smart Brevity: kriseopdatering | [SKILL.md](skills/smart-brevity-krisebesked/SKILL.md) | [.txt](til-andre-ai/smart-brevity/159-smart-brevity-krisebesked.txt) |
| 160 | Smart Brevity som husstil | [SKILL.md](skills/smart-brevity-husstil/SKILL.md) | [.txt](til-andre-ai/smart-brevity/160-smart-brevity-husstil.txt) |

### Mediemåling (11)

| Nr | Skill | Claude | Andre AI |
|---|---|---|---|
| 161 | PR-KPI'er og måleramme | [SKILL.md](skills/pr-kpi-raamevaerk/SKILL.md) | [.txt](til-andre-ai/mediemaaling/161-pr-kpi-raamevaerk.txt) |
| 162 | Share of voice, prominens og spredning | [SKILL.md](skills/share-of-voice-og-prominens/SKILL.md) | [.txt](til-andre-ai/mediemaaling/162-share-of-voice-og-prominens.txt) |
| 163 | Tone, følelser og framing | [SKILL.md](skills/tone-og-framing/SKILL.md) | [.txt](til-andre-ai/mediemaaling/163-tone-og-framing.txt) |
| 164 | Budskabsgennemslag og talspersoner | [SKILL.md](skills/budskabsgennemslag/SKILL.md) | [.txt](til-andre-ai/mediemaaling/164-budskabsgennemslag.txt) |
| 165 | Temaer, dagsorden og ejerskab af emner | [SKILL.md](skills/temaer-og-dagsorden/SKILL.md) | [.txt](til-andre-ai/mediemaaling/165-temaer-og-dagsorden.txt) |
| 166 | Journalister og proaktiv presseindsats | [SKILL.md](skills/journalistanalyse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/166-journalistanalyse.txt) |
| 167 | Omdømmerisici i mediebilledet | [SKILL.md](skills/omdoemmerisici-i-medierne/SKILL.md) | [.txt](til-andre-ai/mediemaaling/167-omdoemmerisici-i-medierne.txt) |
| 168 | PR-effekt på trafik, søgning og AI-svar | [SKILL.md](skills/pr-trafik-og-soegning/SKILL.md) | [.txt](til-andre-ai/mediemaaling/168-pr-trafik-og-soegning.txt) |
| 169 | Engagement, indflydelse og tredjepartsvalidering | [SKILL.md](skills/engagement-og-indflydelse/SKILL.md) | [.txt](til-andre-ai/mediemaaling/169-engagement-og-indflydelse.txt) |
| 170 | Narrativ hastighed og spredning | [SKILL.md](skills/narrativ-hastighed/SKILL.md) | [.txt](til-andre-ai/mediemaaling/170-narrativ-hastighed.txt) |
| 171 | Analysebrief til AI i måling | [SKILL.md](skills/analysebrief-til-maaling/SKILL.md) | [.txt](til-andre-ai/mediemaaling/171-analysebrief-til-maaling.txt) |

## Kilder og licens

Metoderne bygger på Copenhagen Review of Communications promptbiblioteker om kommunikation og krisekommunikation, på GCS Assist fra den britiske regeringskommunikation (Apache 2.0) og på inspiration fra Gudeas Complete Claude Guide for Comms. Al tekst er skrevet til biblioteket.

Udgivet under CC BY 4.0, se [LICENS.md](LICENS.md). De dele, der er tilpasset fra GCS Assist, er også under Apache 2.0, se [APACHE-2.0.txt](APACHE-2.0.txt).

Skills forbereder arbejdet. De er ikke juridisk rådgivning, og du står selv inde for det, du sender ud.
