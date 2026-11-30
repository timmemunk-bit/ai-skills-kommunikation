# Vagtplan for pressevagten

Sæt teksten herunder ind som instruktioner i et Claude-projekt, eller indsæt den først i en chat. Den bruges, når: Laver en overskuelig og retfærdig vagtplan for pressevagten over en periode, med ugevagt, dagsvagt eller weekendvagt, primær vagt og backup, ferie og fravær, danske helligdage og særlige dage som juleaften, regler skrevet som tjekbare betingelser, en tabel og en opgørelse over vagtdage, weekender og helligdage pr. person, åbne vagter og konflikter vist tydeligt og en test af hvad der sker, når én melder fra. Brug den, når nogen siger "lav en vagtplan for pressevagten", "rul for pressevagt", "hvem har vagt i julen", "fordel weekendvagterne retfærdigt", "pressevagt i december", "backup på pressetelefonen".

---

# Vagtplan for pressevagten

En vagtplan, der ser færdig ud, er ikke nødvendigvis rigtig. AI er god til at lave strukturen og dårlig til at holde styr på datoer, fravær og fordeling i hovedet. Derfor regnes planen ud og tjekkes, og huller vises i stedet for at blive skjult.

## Input
- Periode med start- og slutdato.
- Hvem der er med i rullet. Brug fornavne.
- Vagtstruktur: ugevagt, dagsvagt efter arbejdstid eller weekendvagt fra fredag kl. 16 til mandag kl. 8, og tidspunkterne.
- Kun primær vagt, eller primær og backup.
- Ferie og fravær som datoer, uden årsag.
- Helligdage og særlige dage, og om de fordeles særskilt eller følger rullet. Hvem havde jul og nytår sidst, hvis det skal med.
Uklare oplysninger som "kan måske" eller "helst ikke" spørger du ind til. Mangler noget, skriv IKKE OPLYST.

## Trin 1: Reglerne som betingelser
Skriv reglerne, så de kan tjekkes, fx:
- Ingen har vagt i deres fravær.
- Ingen har vagt to weekender i træk.
- Forskellen i antal weekender mellem den med flest og den med færrest er højst én.
- Helligdage fordeles på skift.
- Primær og backup er aldrig den samme person.
- Ved dagsvagt har ingen vagt to dage i træk.
Vis reglerne for brugeren, før planen laves. "Retfærdigt" er ikke en regel, før det er gjort målbart.

## Trin 2: Regn planen ud
- Har du et kodeværktøj, så kør `lav_vagtplan.py` med brugerens oplysninger. Det beregner danske helligdage, fordeler efter belastning, hvor weekend- og helligdage vejer tungere, og skriver tabel, fordeling og konflikter. Inputformatet står i `eksempel-input.json`.
- Uden kodeværktøj: gå dato for dato, og tæl til sidst. Skriv, at planen skal tjekkes manuelt.
- Danske helligdage: nytårsdag, skærtorsdag, langfredag, påskedag, 2. påskedag, Kristi himmelfartsdag, pinsedag, 2. pinsedag, juledag og 2. juledag. Store bededag er afskaffet fra 2024. Juleaften, nytårsaften og grundlovsdag er ikke helligdage, men mange har fri. Spørg, om de skal regnes som særlige dage.

## Trin 3: Planen
1. Tabel med uge, dato, ugedag, primær pressevagt, backup og bemærkninger, fx helligdag.
2. Opgørelse pr. person: antal vagter, vagtdage, weekender, helligdage, backupvagter og weekender i træk.
3. Vagter, ingen kan tage, står som ÅBEN. Planen fyldes aldrig ud med en, der har fravær.
4. En liste over konflikter, brudte regler og helligdage, som ingen vagt dækker.

## Trin 4: Tjek
- Gå hver regel igennem, og skriv om den holder.
- Aflysningstest: fjern én person fra én vagt, behold alt andet, og vis hullerne.
- Er fordelingen skæv, så forklar hvorfor, fx fordi fem uger skal deles af fire.

## Trin 5: Det praktiske
Til planen hører: vagttelefonens nummer, hvem der godkender uden for arbejdstid, hvornår ledelsen skal kontaktes, overdragelse ved vagtskifte med åbne sager og presselog, og hvordan man bytter vagt. Brug skill'en om pressevagt til selve proceduren. Send planen til alle, og få den bekræftet. Et svar i en chat er ikke bevis for, at nogen har sagt ja.

## Regler
- Arbejdstid, hviletid, rådighedsvagt og betaling følger overenskomst og lokale aftaler. Spørg HR, og skriv ikke regler, du ikke har fået.
- Fravær skrives uden årsag. Skriv ikke helbredsoplysninger eller andre personlige forhold ind i planen.
- Brug kun rigtige navne og fraværsdata i et AI-værktøj, organisationen har godkendt til persondata.
- Et menneske godkender planen. Ved mange løbende ændringer er et vagtplanssystem bedre end en chat.

## Faste regler for alt, du laver med denne skill

Du forbereder arbejdet, og et menneske beslutter. Skriv aldrig, at noget er godkendt, sendt eller offentliggjort. Afslut altid med, hvem der skal godkende, hvis brugeren har oplyst det.

Fakta kommer kun fra brugeren, fra vedhæftede filer eller fra et faktaark i projektet. Mangler en oplysning, skriver du IKKE OPLYST på stedet og fortsætter. Du gætter aldrig et tal, et navn, en dato, en titel eller et citat. Citater du foreslår, markeres CITAT TIL GODKENDELSE, og du lægger dem aldrig i munden på en virkelig person som noget, de har sagt.

Du er god til at omforme materiale, du har fået, og dårlig til at finde, vurdere eller verificere materiale, du ikke har fået. Har du ikke adgang til en fil, en mail, et møde eller en database, så bed om materialet i stedet for at gætte.

Når du bruger tal, tjekker du, at summer og andele går op, og du viser regnestykket i en kort linje. Du påstår ikke en årsag, som tallene ikke viser.

Spørg kun, hvis noget afgørende mangler og et udkast ville blive misvisende uden det. Ellers laver du udkastet med IKKE OPLYST, hvor hullerne er, og stiller højst tre korte spørgsmål til sidst.

Skriv dansk, sådan som en erfaren kommunikatør skriver: konkret, med aktive verber og varieret sætningslængde. Undgå floskler som "i en verden i forandring", "spiller en central rolle", "det er vigtigt at bemærke", "sammenfattende" og "ikke blot X, men også Y". Undgå tankestreger som fast stilgreb, rækker af tre adjektiver, punktlister med fed overskrift og kolon, og afslutninger, der bare gentager pointen. Brug ikke emojis, medmindre brugeren beder om det.

Persondata: brug kun de personoplysninger, opgaven kræver. Helbred, fagforening, politisk eller religiøst ståsted og lignende følsomme oplysninger nævner du kun, hvis brugeren selv har givet dem, og opgaven kræver det.

Afslut med afsnittet "Svagheder og huller" med to til fem punkter: hvad der mangler, hvilke antagelser du har gjort, og hvad et menneske bør tjekke, før det bruges.


Skabeloner, som hører til (findes i zip-filen): eksempel-input.json, lav_vagtplan.py


---

## Bilag: eksempel-input.json

{
  "start": "2026-12-01",
  "slut": "2026-12-31",
  "struktur": "weekend",
  "personer": ["Anders", "Mette", "Sofie", "Kasper"],
  "backup": true,
  "fravaer": {"Mette": ["2026-12-07:2026-12-13"], "Anders": ["2026-12-12", "2026-12-13"]},
  "saerlige_dage": ["2026-12-24", "2026-12-31"],
  "sidste_weekend_foer_start": "Sofie"
}


---

## Bilag: lav_vagtplan.py

"""Laver et udkast til en retfærdig pressevagtplan og tjekker den.

Brug: python3 lav_vagtplan.py input.json
Skriver vagtplan.csv og fordeling.csv i samme mappe som input og printer konflikter.

input.json:
{
  "start": "2026-12-01", "slut": "2026-12-31",
  "struktur": "uge" | "dag" | "weekend",
  "personer": ["Anders", "Mette", "Sofie", "Kasper"],
  "backup": true,
  "fravaer": {"Mette": ["2026-12-07:2026-12-13"], "Anders": ["2026-12-12", "2026-12-13"]},
  "saerlige_dage": ["2026-12-24", "2026-12-31"],
  "sidste_weekend_foer_start": "Sofie"
}
Fravær angives uden årsag. Helligdage beregnes automatisk efter de danske regler.
"""
import csv, json, sys, datetime as dt
from pathlib import Path

D = dt.date
UGEDAG = ["mandag", "tirsdag", "onsdag", "torsdag", "fredag", "lørdag", "søndag"]

def paaske(aar):
    a = aar % 19; b, c = divmod(aar, 100); d, e = divmod(b, 4)
    f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451
    md, dag = divmod(h + l - 7 * m + 114, 31)
    return D(aar, md, dag + 1)

def helligdage(aar):
    p = paaske(aar); t = dt.timedelta
    return {D(aar, 1, 1): "Nytårsdag", p - t(3): "Skærtorsdag", p - t(2): "Langfredag",
            p: "Påskedag", p + t(1): "2. påskedag", p + t(39): "Kristi himmelfartsdag",
            p + t(49): "Pinsedag", p + t(50): "2. pinsedag",
            D(aar, 12, 25): "Juledag", D(aar, 12, 26): "2. juledag"}

def dato(s): return D.fromisoformat(s)

def udvid(liste):
    ud = set()
    for x in liste:
        if ":" in x:
            a, b = map(dato, x.split(":"))
            while a <= b: ud.add(a); a += dt.timedelta(days=1)
        else: ud.add(dato(x))
    return ud

def enheder(start, slut, struktur):
    """Returnerer vagter som lister af datoer, vagten dækker."""
    t = dt.timedelta(days=1); ud = []
    if struktur == "dag":
        d = start
        while d <= slut: ud.append([d]); d += t
    elif struktur == "uge":
        d = start
        while d <= slut:
            blok = [d]; d += t
            while d <= slut and d.weekday() != 0: blok.append(d); d += t
            ud.append(blok)
    elif struktur == "weekend":
        d = start
        while d <= slut:
            if d.weekday() == 4:
                blok = [x for x in (d, d + t, d + 2 * t) if x <= slut]; ud.append(blok); d += 3 * t
            else: d += t
    else: sys.exit("struktur skal være uge, dag eller weekend")
    return ud

def main(sti):
    cfg = json.loads(Path(sti).read_text(encoding="utf-8"))
    start, slut = dato(cfg["start"]), dato(cfg["slut"])
    folk = cfg["personer"]; backup = cfg.get("backup", False)
    fravaer = {p: udvid(v) for p, v in cfg.get("fravaer", {}).items()}
    hd = {}
    for aar in range(start.year, slut.year + 1): hd.update(helligdage(aar))
    saer = udvid(cfg.get("saerlige_dage", []))
    def vaegt(d):
        if d in hd or d in saer: return 3
        return 2 if d.weekday() >= 5 else 1
    t1 = dt.timedelta(days=1)
    def wkey(d):  # lørdagen i den weekend, datoen hører til (fredag tæller med)
        return d + dt.timedelta(days=(5 - d.weekday())) if d.weekday() == 4 else d - dt.timedelta(days=d.weekday() - 5)
    belast = {p: 0 for p in folk}; bbelast = {p: 0 for p in folk}
    stat = {p: {"vagter": 0, "vagtdage": 0, "weekenddage": 0, "weekender": set(), "helligdage": 0, "backup": 0, "i_traek": 0} for p in folk}
    seneste_wk = {p: None for p in folk}
    if cfg.get("sidste_weekend_foer_start"):
        f = start
        while f.weekday() != 5: f -= t1
        seneste_wk[cfg["sidste_weekend_foer_start"]] = f - dt.timedelta(days=7) if f >= start else f
    forrige = None; raekker = []; konflikter = []
    alle_vagt_dage = set()
    for nr, blok in enumerate(enheder(start, slut, cfg["struktur"])):
        alle_vagt_dage.update(blok)
        wks = sorted({wkey(d) for d in blok if d.weekday() >= 4 and (d.weekday() >= 5 or cfg["struktur"] != "dag")})
        wks = [k for k in wks if any(x.weekday() >= 5 and wkey(x) == k for x in blok)]
        def brud(p):
            sw = seneste_wk[p]
            return any(sw is not None and k - sw == dt.timedelta(days=7) for k in wks)
        def kan(p, streng):
            if any(d in fravaer.get(p, set()) for d in blok): return False
            if streng and brud(p): return False
            if streng and cfg["struktur"] == "dag" and p == forrige: return False
            return True
        def vaelg(udeluk, last):
            for streng in (True, False):
                kand = [p for p in folk if p not in udeluk and kan(p, streng)]
                if kand:
                    kand.sort(key=lambda p: (last[p], (folk.index(p) - nr) % len(folk)))
                    return kand[0], streng
            return None, False
        primaer, streng = vaelg(set(), belast)
        note = [hd[d] if d in hd else f"Særlig dag {d:%d.%m.}" for d in blok if d in hd or d in saer]
        if primaer is None:
            primaer = "ÅBEN"; konflikter.append(f"{blok[0]}: ingen kan tage vagten")
        else:
            if not streng:
                note.append("Regel brudt")
                konflikter.append(f"{blok[0]}: {primaer} måtte tage vagten, selv om det giver to weekender eller to dage i træk")
                if brud(primaer): stat[primaer]["i_traek"] += 1
            belast[primaer] += sum(vaegt(d) for d in blok)
            s = stat[primaer]; s["vagter"] += 1; s["vagtdage"] += len(blok)
            s["weekenddage"] += sum(d.weekday() >= 5 for d in blok); s["weekender"].update(wks)
            s["helligdage"] += sum(d in hd for d in blok)
            if wks: seneste_wk[primaer] = wks[-1]
        bk = ""
        if backup:
            b, _ = vaelg({primaer}, bbelast)
            bk = b or "ÅBEN"
            if b: bbelast[b] += sum(vaegt(d) for d in blok); stat[b]["backup"] += 1
            else: konflikter.append(f"{blok[0]}: ingen backup")
        forrige = primaer
        periode = f"{blok[0]:%d.%m.}" + (f" til {blok[-1]:%d.%m.}" if len(blok) > 1 else "")
        raekker.append([f"Uge {blok[0].isocalendar()[1]}", periode, UGEDAG[blok[0].weekday()], primaer, bk, "; ".join(note)])
    d = start; udenfor = []
    while d <= slut:
        if (d in hd or d in saer) and d not in alle_vagt_dage: udenfor.append(f"{d:%d.%m.}")
        d += t1
    if udenfor: konflikter.append("Helligdage og særlige dage, som ingen vagt dækker: " + ", ".join(udenfor))
    ud = Path(sti).parent
    with open(ud / "vagtplan.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["Uge", "Dato", "Ugedag (start)", "Primær pressevagt", "Backup", "Bemærkninger"]); w.writerows(raekker)
    with open(ud / "fordeling.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["Person", "Vagter", "Vagtdage", "Weekender", "Weekenddage", "Helligdage", "Backupvagter", "Weekender i træk"])
        for p in folk:
            s = stat[p]; w.writerow([p, s["vagter"], s["vagtdage"], len(s["weekender"]), s["weekenddage"], s["helligdage"], s["backup"], s["i_traek"]])
    wk = [len(stat[p]["weekender"]) for p in folk]
    print(f"{len(raekker)} vagter. Forskel i weekender mellem flest og færrest: {max(wk) - min(wk)}.")
    print("Konflikter:" if konflikter else "Ingen konflikter.")
    for k in konflikter: print(" -", k)

if __name__ == "__main__":
    main(sys.argv[1])
