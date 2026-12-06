#!/usr/bin/env python3
"""A 16. modul diasora: Felhőbe telepítés és üzemeltetés (óravázlat-szerkezet: egységenként cél, tartalom, ellenőrzés, gyakorlás)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
LAB = f"{WEB}/gyakorlat/laborok/16-felho.html"
d = Diasor(Path(__file__).parent / "sablon.pptx", "A vibe codingtól az ágensalapú szoftverfejlesztésig · 16. modul")


def celdia(szam, cim, kerdes, eredmeny, jegyzet):
    d.szakasz(szam, cim, kerdes, [eredmeny], jegyzet)


def ellenorzo(rovat, kerdes, valaszok, helyes, magyarazat, tevkep):
    betuk = "ABCD"
    s = d.tartalom(rovat, "Ellenőrizd magad", f"Kérdezd meg a csoportot, adj fél percet, majd szavaztass. Helyes válasz: {betuk[helyes]}. {magyarazat} Tipikus tévképzet: {tevkep}", lead=kerdes)
    for i, v in enumerate(valaszok):
        y = 2.25 + i * 0.78
        d.doboz(s, 0.95, y, 11.45, 0.64, SZURKE)
        t = d.tb(s, 1.1, y, 0.5, 0.64, betuk[i], anchor=MSO_ANCHOR.MIDDLE, meret=16, szin=KEK, betu=RALEWAY)
        t.text_frame.paragraphs[0].runs[0].font.bold = True
        d.tb(s, 1.65, y, 10.6, 0.64, v, anchor=MSO_ANCHOR.MIDDLE, meret=14)
    d.kulcs(s, f"Több kérdés: {WEB}/oktatas/tesztek/16.html", y=5.55)


def gyakorolj(n, cim, mit, jegyzet):
    s = d.tartalom("Most gyakorolj", f"{n}. feladat: {cim}", jegyzet, lead=f"Gyakorlati útmutató, 16. gyakorlat, {n}. feladat")
    d.oldalkartya(s, "Alapfeladat", mit, x=0.95, y=2.0, w=11.45, h=3.2, meret=15)
    d.kulcs(s, "Ellenőrzés a feladat végén: „Ezt kell látnod”. Aki kész, a bővítő feladattal folytatja.", y=5.45)


# --- nyitás -------------------------------------------------------------------
d.cimdia("Felhőbe telepítés és üzemeltetés", "A vibe codingtól az ágensalapú szoftverfejlesztésig – 16. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/16-felho.html\nGyakorlat: {LAB}\nKiindulás: m16-start · Mintamegoldás: m16-kesz → m16-dontesek; 6–7. pull request; SPEC 004, ADR-0008.")

s = d.tartalom("Nyitó eset", "Minden zöld – és élesben mégsem menne", """Meséld el a nyitó történetet szakszavak nélkül: a szolgáltató adatbázisának címe egy apróságban eltért, a mentőprogram régebbi volt az adatbázis-kiszolgálónál, a próbakörnyezet nem a kipróbálandó kódot futtatta, és a webszerver e-mail-címet naplózott. Kérdezd meg: melyik hibát fogta volna meg egy egységteszt? Egyiket sem – mind a kód és a környezet határán van.""",
               lead="Négy hiba az élesítés előtti próbán – egyik sem a program saját logikájában.")
d.nagyszamok(s, [("4", "hiba a kód és a környezet határán", "egyiket sem mutatta ki addigi teszt"), ("1", "e-mail-cím a naplóban", "egy könyvtár alapbeállítása miatt"), ("0", "éles hozzáférés az ágensnél", "a határt előre ki kell jelölni")], y=2.2, h=2.8)
d.kulcs(s, "A telepítés néhány perc; az üzemeltetés folyamatos feladat – és benne döntések, amelyek nem a fejlesztőéi.", y=5.3)

s = d.tartalom("Napirend", "Öt egység: cél, tartalom, ellenőrzés, gyakorlás", "Mutasd meg az utat: minden egység egy tanulási eredményhez tartozik, a végén ellenőrző kérdés, majd a gyakorlati útmutató azonos sorszámú feladata.")
for i, (a, b) in enumerate([("01", "Felhőmodellek és a platformdöntés"), ("02", "Telepítés kódként"), ("03", "Megfigyelhetőség"), ("04", "Üzemeltetés ágenssel"), ("05", "Mentés, költség, megfelelés")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 7.2, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 5.8, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Ritmus egységenként", ["olvasd: rövid magyarázat", "ellenőrizd: egy kérdés", "gyakorold: n. feladat", "a végén: összegző feladat, napló"], x=8.4, y=1.5, w=4.0, h=3.8, meret=14)

# --- 1. egység ---------------------------------------------------------------
celdia("01", "Felhőmodellek", "Mennyit vegyen át a szolgáltató az üzemeltetésből – és ki dönt róla?",
       "Kiválasztja és megindokolja a felhőmodellt, és felismeri, mi a termékgazda döntése.",
       "Kérdezd meg: ki üzemeltetett már szervert? Mit kellett rajta karbantartani?")

s = d.tartalom("01 · Modellek", "Négy szint, négy teher", """Négy kérdés segít: van-e folyamatosan futó része, hány összetevő van, ki üzemelteti, mennyire kritikus. Futó eset: API, folyamatosan futó munkás, statikus felület, PostgreSQL. A fejlesztő PaaS-t javasolt; a termékgazda virtuális gépet választott (K-15), egyszerű üzemeltetéssel (K-16), örök mentéssel (K-17). A váltás olcsó volt, mert az alkalmazás szabványos elemekre épül: csak a telepítés leírása cserélődött.""")
d.tablazat(s, ["Modell", "Amit a csapat visz", "A rendezvénynaptárhoz"], [["IaaS (virtuális gép)", "OS, frissítés, TLS, mentés", "a termékgazda döntése (K-15)"], ["PaaS", "kép és beállítások", "a fejlesztői javaslat"], ["Konténerplatform", "fürt, hálózat, telepítések", "négy összetevőhöz aránytalan"], ["Szerver nélküli", "függvények", "a munkás folyamatosan fut – nem illik"]], y=1.6, oszlop=[3.0, 4.0, 4.45], meret=13, sormag=0.55)
d.kulcs(s, "A fejlesztő javasol és következményt mutat; a platform a termékgazda döntése.", y=4.7)

ellenorzo("01 · Ellenőrzés", "Kinek a döntése, milyen platformon és hol fusson élesben a rendszer?",
          ["a fejlesztőé, egy ADR elfogadásával", "az ágensé, a költségek összevetése alapján", "a termékgazdáé; a fejlesztő javasol, következményt mutat, és nyitott kérdésként továbbítja", "a platformszolgáltatóé"], 2,
          "A platform költséget, adatkezelést és szolgáltatási szintet is eldönt.", "technikai kérdés, tehát a fejlesztőé.")
gyakorolj(1, "Specifikáció és platformdöntés", ["SPEC 004 interjúval – a döntéseket nyitott kérdésként", "Összevetés a mintaprojekt SPEC-jével", "Fél oldalas javaslat a négy modellről"],
          "Figyelj arra, hogy az ágens ne találjon ki szolgáltatási szintet és megőrzési időt: a mintaprompt kifejezetten tiltja.")

# --- 2. egység ---------------------------------------------------------------
celdia("02", "Telepítés kódként", "Hogyan kerül biztonságosan élesbe egy új változat?",
       "Kódként leírja a telepítést titok nélkül, és biztonságos sorrendet tervez migrációval és készenléti ellenőrzéssel.",
       "Az elv a 12 faktoros alkalmazásé: beállítás a környezetben, egy kép mindenhol. Kérdezd meg: hol él most a jelszó a saját projektjükben?")

s = d.tartalom("02 · Sorrend", "Egy új változat útja élesbe", """Migráció a telepítés előtti lépésben – ha bukik, a régi fut tovább. Forgalom csak a készenléti ellenőrzés után (adatbázis elérhető, séma a kód fején). Az élő ellenőrzés adatbázis nélkül: egy adatbázis-hiba ne indítsa újra a példányt. Tipikus tévképzet: egyetlen egészség-ellenőrzés elég.""")
d.kep(s, str(KEP / "telepites-folyamat.png"), y=1.5, h=3.9)
d.kulcs(s, "A leírásban titok nincs, csak a neve: az értéket a platform előállítja vagy adja, vagy ember viszi fel.", y=5.6)

s = d.tartalom("02 · Két leírás", "Platformszolgáltatás vagy virtuális gép", """PaaS (render.yaml): előnézet pull requestenként, felügyelt adatbázis belső hálózaton, telepítés előtti migráció, készenléti ellenőrzés. Virtuális gép (compose.eles.yaml): Caddy automatikus TLS-sel, kötelező titkok (${…:?}), napi mentés, újraindulás – előnézet nincs, ez a döntés ára. Futó eset: a postgresql:// előtag és a psycopg 3; az előnézet ne a kiadott képet futtassa.""")
d.kod(s, "render.yaml (részlet)", ["previews:", "  generation: automatic", "services:", "  - type: web", "    autoDeployTrigger: off", "    healthCheckPath: /api/ready", "    preDeployCommand: alembic upgrade head"], w=5.6, h=3.4, meret=12)
d.kod(s, "compose.eles.yaml (részlet)", ["db:     nincs ports", "api:    …-api:${RN_VALTOZAT:?}", "caddy:  ports 80, 443 – TLS", "mentes: pg_dump naponta,", "        törlés nélkül", "restart: unless-stopped"], x=6.8, w=5.6, h=3.4, meret=12)
d.kulcs(s, "A konténerképek változatlanok maradtak – csak a telepítés leírása cserélődött.", y=5.55)

ellenorzo("02 · Ellenőrzés", "Mi történik, ha a telepítés előtti lépésben futó migráció elbukik?",
          ["az új példány migráció nélkül elindul", "a telepítés leáll, és a régi változat fut tovább", "a platform automatikusan visszaállítja az adatbázist", "a háttérfolyamat később újrapróbálja"], 1,
          "Ezért fut a migráció a telepítés előtti lépésben.", "a migráció hibája leállítja a szolgáltatást.")
gyakorolj(2, "Készenlét és telepítés kódként", ["/api/ready a séma ellenőrzésével", "render.yaml, majd compose.eles.yaml titok nélkül", "Ellenőrzés: config a kitöltetlen mintával és próbaértékekkel"],
          "A kitöltetlen mintafájllal a config szándékosan bukik – beszéljétek meg, miért jó ez. Tartalék: git diff m16-kesz m16-dontesek -- compose.eles.yaml")

# --- 3. egység ---------------------------------------------------------------
celdia("03", "Megfigyelhetőség", "Honnan tudjuk élesben, mi történik a rendszerben?",
       "Strukturált naplót, metrikákat és riasztást alakít ki személyes adat nélkül, teendővel.",
       "Kérdezd meg: ha egy felhasználó hibát jelent, hogyan találnád meg a kérését a naplóban?")

s = d.tartalom("03 · Jelek", "Napló, metrika, riasztás", """OpenTelemetry: napló, metrika, nyomkövetés; ha egy kérés egy folyamatban marad, napló és metrika elég. Napló: JSON soronként, kérésazonosító, útvonalminta – paraméter és fejléc nélkül. Buktató: a webszerver alapbeállítása e-mail-címet naplózott; a teszt a teljes naplót vizsgálja, mert minden könyvtár ír bele.""")
d.kep(s, str(KEP / "megfigyeles.png"), y=1.5, h=3.9)
d.kulcs(s, "A naplóba nemcsak a saját kódunk ír – a teszt a teljes naplót vizsgálja.", y=5.6)

s = d.tartalom("03 · Aranyjelek", "Mérés és riasztás", """SRE: latencia, forgalom, hibák, telítettség. A telítettséget a valódi szűk keresztmetszet mutatja – itt a kimenő sor, nem a processzor. Címke az útvonalminta és az állapotosztály; vödörhatár a követelmény küszöbén. Riasztás tünetre, for időtartammal, teendővel; a küszöb szolgáltatási döntés (K-16).""")
d.tablazat(s, ["Aranyjel", "Metrika", "Riasztás"], [["Forgalom", "rn_keresek (módszer, minta, osztály)", "–"], ["Hiba", "rn_keresek{osztaly=\"5xx\"}", "arány > 5%, időtartammal"], ["Latencia", "rn_keres_ido_masodperc (hisztogram)", "p95 > 0,5 s (NFR-01)"], ["Telítettség", "rn_kimeno_legregebbi_masodperc", "> 30 perc, 5 percig"]], y=1.6, oszlop=[2.4, 5.0, 4.05], meret=13, sormag=0.55)
d.kulcs(s, "Jó riasztás: tünet, időtartam, emberi teendő – a szabályt és a kézikönyvet teszt köti össze.", y=4.7)

ellenorzo("03 · Ellenőrzés", "A processzor szinte tétlen, a felhasználók mégis késve kapják az e-maileket. Mi mutatja a telítettséget?",
          ["a processzor kihasználtsága", "a beérkező kérések száma", "a kimenő sor hossza és a legrégebbi várakozó elem kora", "az adatbázis mérete"], 2,
          "A telítettséget mindig a valódi szűk keresztmetszet mutatja.", "a telítettség mindig processzor vagy memória.")
gyakorolj(3, "Napló, metrikák és riasztás", ["JSON-napló kérésazonosítóval", "Teszt: e-mail-cím a TELJES naplóban", "Metrikák a négy aranyjel szerint, riasztás teendővel, promtool"],
          "A személyes adatot kereső teszt a mintaprojektben elsőre bukott – hagyd, hogy a hallgatók maguk találják meg, melyik könyvtár naplózott.")

# --- 4. egység ---------------------------------------------------------------
celdia("04", "Üzemeltetés ágenssel", "Miben segít az ágens – és hol a határ?",
       "Megnevezi, mit végezhet egy ágens az üzemeltetésben és egy incidensben, és mit nem.",
       "Két oka van a határnak: a felelősség és a kívülről alakított bemenet (promptinjektálás). Kérdezd meg: ki írhat a naplóba?")

s = d.tartalom("04 · Határ és incidens", "Az ágens olvas és javasol", """Az ágens átnézett naplórészletet kap; idővonalat, hipotézist naplósorral, incidensvázlatot ír. Éles adathoz, titokhoz és telepítési joghoz nem fér hozzá. Incidens: egy ember irányít, előbb a hatás csökkentése, utána az ok, végül hibáztatás nélküli elemzés; személyes adatnál azonnal az adatvédelmi tisztviselő (GDPR 33. cikk, lehetőleg 72 óra).""")
d.tablazat(s, ["Az ágens az üzemeltetésben…", "Szabad?"], [["átnézett naplórészletet elemez", "igen"], ["incidensjelentést vázol a sablonból", "igen, ember átnézi"], ["nyilvános végpontokat ellenőriz ütemezetten", "igen, csak olvasva"], ["éles adatbázis, titok, telepítési jog", "nem"], ["éles migráció, visszaállítás, adatjavítás", "nem"]], y=1.6, oszlop=[7.4, 4.05], meret=13, sormag=0.5)
d.kulcs(s, "Mintaprompt: tények naplósorral, feltételezések külön, hiányzó adat megnevezve – parancs nélkül.", y=4.9)

ellenorzo("04 · Ellenőrzés", "Mi a helyes sorrend egy incidensben?",
          ["előbb az okot kell megtalálni, csak utána szabad visszaállítani", "egy ember irányít, előbb csökkenti a hatást, utána keresi az okot, végül hibáztatás nélküli elemzés készül", "az ágens dönt a visszaállításról, ember utólag jóváhagyja", "az elemzés a hibát okozó fejlesztő megnevezésével kezdődik"], 1,
          "Az elemzés arra keres választ, mi tette lehetővé a hibát.", "visszaállítani csak akkor szabad, ha már értjük az okot.")
gyakorolj(4, "Szimulált incidens", ["Riasztási küszöb helyben lecsökkentve (nem commitolni!)", "A levélfogó leállítása, riasztás „pending”, majd „firing”", "Átnézett napló az ágensnek, elemzés a sablonnal"],
          "Ha a riasztás nem vált, ellenőrizd a helyi küszöböt és a for időt. A levélfogó újraindítása után a sornak magától ki kell ürülnie (ADR-0005).")

# --- 5. egység ---------------------------------------------------------------
celdia("05", "Mentés, költség, megfelelés", "Visszaállítható-e az adat, mennyibe kerül, mit követel a jog?",
       "Mentési és visszaállítási tervet készít, kipróbálja a visszaállítást, és figyelembe veszi a költséget és az adatvédelmet.",
       "Kérdezd meg: honnan tudod, hogy a mentésed jó? Vezesd rá őket: csak abból, ha visszaállítottad.")

s = d.tartalom("05 · Mentés és jog", "A mentés értékét a visszaállítás bizonyítja", """RPO: mennyi adat veszhet el; RTO: mennyi ideig áll a rendszer – a próba ideje ennek becslése. Virtuális gépen a mentési mappát a gépen kívülre is másolni kell. GDPR 32. cikk: kellő idejű visszaállítás, rendszeres tesztelés. GDPR 5. cikk: korlátozott tárolhatóság – az örök mentésben a törölt adat is megmarad: K-18, a termékgazda és az adatvédelmi tisztviselő dönt.""")
d.folyam(s, [("1 Mentés", "logikai mentés"), ("2 Visszaállítás", "ideiglenes adatbázisba"), ("3 Összevetés", "sorok és séma"), ("4 Idő", "az RTO becslése")], y=1.6, h_fej=0.62, h_test=1.1, meret=13)
d.kulcs(s, "Költség: mért terhelés, lejáró ideiglenes környezetek, havi számla a forgalom mellett.", y=3.75)
d.kulcs(s, "A fejlesztő nem dönti el a megőrzést – de nem is hallgatja el.", y=4.5)

ellenorzo("05 · Ellenőrzés", "Mit bizonyít a visszaállítási próba, amit a mentés megléte nem?",
          ["hogy a mentés titkosított", "hogy a mentésből ténylegesen visszaállítható a teljes adat ugyanazzal a sémával, és mennyi ideig tart", "hogy a mentés a gépen kívül van", "hogy a mentés megfelel a GDPR 5. cikkének"], 1,
          "Az eltelt idő a helyreállítási idő (RTO) becslése.", "ha van mentés, van visszaállítás.")
gyakorolj(5, "Visszaállítási próba, költség, megfelelés", ["make visszaallitas-proba (PG_ESZKOZ bashben és PowerShellben)", "Bejegyzés a próbanaplóba", "Mit kell tudnia az adatvédelmi tisztviselőnek a K-18-hoz?"],
          "Ha a helyi pg_dump régebbi a kiszolgálónál, a próba hibával áll le – ez a nyitó történet egyik hibája; a megoldás a kiszolgáló konténerének eszköze.")

# --- zárás ---------------------------------------------------------------------
s = d.tartalom("Zárás", "A módszer nyolc lépésben", "A kézikönyv összefoglaló dobozából. Kérdezd meg: melyik lépés döntés, és kié?")
lep = [("1 Modell", "a felépítéshez"), ("2 Leírás kódként", "titok nélkül"), ("3 Biztonságos sorrend", "migráció, készenlét"), ("4 Négy aranyjel", "napló, metrika"),
       ("5 Riasztás", "tünet, idő, teendő"), ("6 Ágens: olvas", "éles jog nélkül"), ("7 Visszaállítás", "kipróbálva"), ("8 Döntés", "a termékgazdáé")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.1, meret=12)
d.folyam(s, lep[4:], y=3.4, h_fej=0.62, h_test=1.1, meret=12, szinek=[TURKIZ, ZOLD, KEK, NARANCS])
d.kulcs(s, "Az élesben futó rendszert nem az ágens tartja életben – de sokat segít megérteni.", y=5.5)

s = d.tartalom("Ismétlés", "Amire ez a modul épül", "Négy korábbi szakasz; kérdezz rá röviden mindegyikre. Válaszok: egy kép mindenhol, migráció külön (14); kiadás és bővítő migráció (14); migráció és adatbázis (8); MI-specifikus kockázatok, promptinjektálás (13).")
d.kartyak(s, [("15. fejezet", ["Konténerek", "Miért nem indításkor fut a migráció?"]), ("15. fejezet", ["Kiadás", "Miért bővítő a migráció?"]),
              ("9. fejezet", ["Adatbázis és migráció", "Mit tárol az alembic_version?"]), ("14. fejezet", ["MI-specifikus kockázatok", "Ki írhat a naplóba?"])], y=1.6, h=3.0, szin=[KEK, NARANCS, ZOLD, TURKIZ], meret=13)

s = d.tartalom("Összegző feladat", "Részlet az üzemeltetési kézikönyvbe egy új funkcióhoz", f"Gyakorlat: {LAB}#sec-labor-16-osszegzo. A tanulási napló kérdései a gyakorlat végén. Leadandó: az egyoldalas részlet, a döntések nyitott kérdésként.",
               lead="Élesítés, napló, aranyjel, riasztás, az ágens szerepe, mentés – egy oldalon.")
d.oldalkartya(s, "Ahol döntés kell", ["ne döntsd el", "írd fel nyitott kérdésként", "nevezd meg a felelőst", "mutasd a következményt"], x=0.95, y=2.1, w=11.45, h=2.9, meret=15)
d.kulcs(s, f"Fejezetteszt: {WEB}/oktatas/tesztek/16.html", y=5.3)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Beyer et al. (szerk.): Site Reliability Engineering (2016) · Wiggins: The Twelve-Factor App (2011)", "OpenTelemetry: Signals · Prometheus: Alerting rules (2026)",
     "Render: Blueprint YAML Reference; Render Postgres Recovery and Backups (2026)", "Az (EU) 2016/679 rendelet (GDPR) 5., 32. és 33. cikke",
     "Mintaprojekt: specs/004-uzemeltetes, docs/adr/0008-uzemeltetes.md, docs/uzemeltetes.md, compose.eles.yaml, uzemeltetes/ (m16-dontesek)"], meret=13, ter=5)

d.ment(KI / "16-felho.pptx")
print("kész:", len(d.prs.slides), "dia")
