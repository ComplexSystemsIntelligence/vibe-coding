#!/usr/bin/env python3
"""A 15. modul diasora: Felhőbe telepítés és üzemeltetés."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pe_v9 import *

KEP = Path(__file__).parent / "kepek"
KI = Path(__file__).parents[1] / "diasorok"; KI.mkdir(exist_ok=True)
WEB = "https://complexsystemsintelligence.github.io/vibe-coding"
d = Diasor(Path(__file__).parent / "sablon.pptx", "Vibe coding és MI-ágensek · 15. modul")

d.cimdia("Felhőbe telepítés és üzemeltetés", "Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel – 15. modul\nifj. Abonyi János · dr. Abonyi János · Pannon Egyetem",
         f"Kézikönyv: {WEB}/kezikonyv/fejezetek/15-felho.html\nGyakorlat: {WEB}/gyakorlat/laborok/15-felho.html\nMintamegoldás: rendezvenynaptar, m15-start → m15-kesz → m15-dontesek; 6–7. pull request; SPEC 004, ADR-0008.")

s = d.tartalom("Bevezetés", "A mai alkalom: felépítés és eredmények", "Öt szakasz; a futó esetben a rendezvénynaptár telepítési leírást, készenléti ellenőrzést, strukturált naplót, metrikákat, riasztásokat és kipróbált visszaállítást kap.")
for i, (a, b) in enumerate([("01", "Felhőmodellek"), ("02", "Telepítés kódként"), ("03", "Megfigyelhetőség"), ("04", "Üzemeltetés ágenssel"), ("05", "Mentés, költség, megfelelés")]):
    y = 1.5 + i * 0.78
    d.doboz(s, 0.87, y, 6.37, 0.6, SZURKE)
    t = d.tb(s, 1.02, y, 1.2, 0.6, a, anchor=MSO_ANCHOR.MIDDLE, meret=13, szin=KEK, betu=RALEWAY); t.text_frame.paragraphs[0].runs[0].font.bold = True
    d.tb(s, 2.2, y, 4.9, 0.6, b, anchor=MSO_ANCHOR.MIDDLE, meret=14)
d.oldalkartya(s, "Az alkalom végén a résztvevő…", ["felhőmodellt választ és indokol", "telepítést ír le kódként", "naplót, metrikát, riasztást épít", "kijelöli az ágens helyét", "kipróbálja a visszaállítást"], x=7.8, y=1.5, w=4.6, h=4.6, meret=14)

s = d.tartalom("Nyitó eset", "Minden ellenőrzés zöld – és élesben mégsem menne", """Az élesítés előkészítése négy hibát talált, amelyet egyetlen addigi teszt sem: a felügyelt adatbázis címével az alkalmazás el sem indult volna; a CI-ban a mentőprogram megtagadta a mentést; az előnézet nem a pull request kódját futtatta volna; és a webszerver hozzáférési naplója a lekérdezési paraméterekkel együtt rögzítette a címet – benne e-mail-címmel.""",
               lead="Mindegyik hiba a kód és a platform határán jelentkezik.")
d.nagyszamok(s, [("4", "hiba az élesítés határán", "egyik sem a saját logikában"), ("2", "jogi vonatkozású", "személyes adat a naplóban; visszaállíthatóság"), ("0", "éles hozzáférés az ágensnél", "alapelvek, 7. pont")], y=2.3, h=2.7)
d.kulcs(s, "A telepítés néhány perc; az üzemeltetés folyamatos feladat.", y=5.3)

d.szakasz("01", "Felhőmodellek", "Mennyit vegyen át a szolgáltató az üzemeltetésből?",
          ["Megkülönbözteti az IaaS-t, a PaaS-t, a konténerplatformot és a szerver nélküli modellt", "A felépítéshez választ, nem divatból", "Mérsékli a kötöttséget"], "Szakasznyitó.")

s = d.tartalom("01 · Modellek", "Négy szint, négy teher", """A rendezvénynaptár: API, folyamatosan futó munkás, statikus felület, PostgreSQL – kis csapat, külön üzemeltető nélkül. A fejlesztő PaaS-t javasolt; a termékgazda virtuális gépet választott (K-15), egyszerű üzemeltetéssel (K-16). A váltás olcsó volt: a kötöttséget szabványos elemek mérséklik: konténerkép, környezeti változók, szabványos adatbázis, szabványos kimenetre írt napló.""")
d.tablazat(s, ["Modell", "Amit a csapat visz", "A rendezvénynaptárhoz"], [["IaaS (virtuális gép)", "OS, frissítés, TLS, mentés", "a termékgazda döntése (K-15)"], ["PaaS", "kép és beállítások", "a fejlesztői javaslat"], ["Konténerplatform", "fürt, hálózat, telepítések", "négy összetevőhöz aránytalan"], ["Szerver nélküli", "függvények", "a munkás folyamatosan fut – nem illik"]], y=2.75, oszlop=[3.0, 4.0, 4.45], meret=12.5, sormag=0.5)

d.szakasz("02", "Telepítés kódként", "Hogyan kerül biztonságosan élesbe egy új változat?",
          ["Verziókezelt leírást ír titok nélkül", "Megkülönbözteti az élő- és a készenléti ellenőrzést", "Migrációval és visszaállítással tervez"], "Szakasznyitó.")

s = d.tartalom("02 · Leírás", "Egy fájl: szolgáltatások, adatbázis, régió", """Három környezet, egy kép (12 faktor): fejlesztői; előnézeti – pull requestenként, saját adatbázissal, mintaadattal, levélküldés nélkül; éles – ember telepíti. A titkok három forrása: a platform képzi (generateValue), a platform adja (fromDatabase), ember viszi fel (sync: false).""")
d.kod(s, "render.yaml (részlet)", ["previews:", "  generation: automatic", "services:", "  - type: web", "    runtime: docker", "    autoDeployTrigger: off", "    region: frankfurt", "    healthCheckPath: /api/ready", "    preDeployCommand: alembic upgrade head"], h=3.5, meret=12.5)
d.oldalkartya(s, "Amit a CI ellenőriz", ["a Blueprint a platform JSON-sémája szerint", "a riasztási szabályok promtool-lal", "a felület képe elindul a megadott API-címmel", "visszaállítási próba minden futáskor"], h=3.5)

s = d.tartalom("02 · Döntés", "A termékgazda döntése: virtuális gép", """K-15: virtuális gép, a helye nem szempont. K-16: nem üzemkritikus, maradjon egyszerű – nincs ügyelet, nincs éles megfigyelő kiszolgáló. K-17: a mentéseket örökre megőrizzük. A konténerképek változatlanok; a telepítés leírása egy Compose-fájl lett, az előnézeti környezet elmaradt – ez a döntés ára.""",
               lead="A fejlesztő javasol és következményt mutat; a döntés a termékgazdáé.")
d.kod(s, "compose.eles.yaml (részlet)", ["db:      postgres:17, nincs ports", "api:     …-api:${RN_VALTOZAT:?}", "munkas:  python -m app.munkas", "web:     API_CIM: api:8000", "caddy:   reverse-proxy --from ${RN_TARTOMANY:?}", "         ports: 80, 443  # automatikus TLS", "mentes:  pg_dump -Fc naponta, törlés nélkül", "restart: unless-stopped (mindegyik)"], y=2.45, h=3.0, meret=12)
d.oldalkartya(s, "Ami változott", ["titkok: .env.eles a gépen", "telepítés: pull, migráció, up -d", "előnézet: nincs", "új nyitott kérdés: K-18"], y=2.45, h=3.0)

s = d.tartalom("02 · Sorrend", "Egy új változat útja élesbe", """Migráció a telepítés előtti lépésben – ha bukik, a régi változat fut tovább. Forgalom csak a /api/ready után: elérhető adatbázis és a kód migrációs fején álló séma. A /api/health adatbázis nélkül: egy adatbázis-hiba ne indítsa újra a példányt.""")
d.kep(s, str(KEP / "telepites-folyamat.png"), y=1.95, h=3.6)
d.kulcs(s, "Bővítő migrációk: a kód adatbázis-visszaállítás nélkül is visszaállítható.", y=5.75)

s = d.tartalom("02 · Futó eset", "Amit az élesítés előkészítése talált", """1. A platform címe postgresql:// – az SQLAlchemy ebből psycopg2-t keres, ami nincs; javítás és teszt (REQ-306). 2. A CI futtató gépének pg_dump-ja régebbi a kiszolgálónál – a próba a kiszolgáló konténerének eszközét használja. 3. A kiadott kép telepítése az előnézetben is ugyanazt a képet futtatta volna – ezért a platform a Dockerfile-ból épít.""",
               lead="A platform dokumentációja ezt nem tárgyalja – a kérdést nekünk kell feltenni.")
d.kartyak(s, [("Kiadott kép", ["pontosan az ellenőrzött kép élesben", "az előnézet nem a PR kódja", "", "**Előnézetnél nem működik.**"]),
              ("Dockerfile-ból", ["az előnézet a PR ágából épül", "ugyanaz a Dockerfile és zárolt függőség", "", "**A minta ezt választja.**"])], y=2.75, h=2.6, szin=[NARANCS, ZOLD], meret=12.5)

d.szakasz("03", "Megfigyelhetőség", "Honnan tudjuk élesben, mi történik a rendszerben?",
          ["Strukturált naplót ír kérésazonosítóval, személyes adat nélkül", "A négy aranyjel szerint mér", "Tünetre riaszt, teendővel"], "Szakasznyitó.")

s = d.tartalom("03 · Jelek", "Napló, metrika, állapot – és ki olvassa", """Az OpenTelemetry jelei: napló (esemény), metrika (mérés), nyomkövetés (egy kérés útja). Egy kérés itt egy folyamaton belül marad, ezért a minta naplóra és metrikára épít. A riasztás tünetre szól, és mindegyikhez emberi teendő tartozik; az ágens átnézett naplórészletet kap.""")
d.kep(s, str(KEP / "megfigyeles.png"), y=1.95, h=3.6)
d.kulcs(s, "Élesben JSON soronként; minden sorban a kérésazonosító (X-Request-ID).", y=5.75)

s = d.tartalom("03 · Buktató", "Személyes adat a naplóban", """A webszerver alapértelmezett hozzáférési naplója a teljes címet rögzíti, a lekérdezési paraméterekkel együtt – a fejlesztői bejelentkezésnél e-mail-címmel. A teszt a teljes naplóban keresett, és egy idegen könyvtár sorában találta meg. Javítás: a webszerver hozzáférési naplója kikapcsolva; saját sor útvonalmintával, paraméter és fejléc nélkül.""",
               lead="A naplóba minden használt könyvtár ír – a saját alapbeállítása szerint.")
d.kod(s, "Egy hozzáférési sor (élesben)", ['{"ido": "2026-12-06T09:14:03.212+00:00",', ' "szint": "INFO", "naplozo": "rendezvenynaptar.hozzaferes",', ' "keres": "10f17025dee6404f9f1aa28e0caea4b9",', ' "utvonal": "/api/rendezvenyek/{rendezvenyId}",', ' "allapot": 404, "ms": 8.4}'], y=2.55, h=2.6, meret=12)
d.oldalkartya(s, "NFR-03 teszttel", ["?email=… kérés után", "a teljes naplóban keres", "e-mail-cím és azonosító nem lehet benne"], y=2.55, h=2.6)

s = d.tartalom("03 · Metrikák", "A négy aranyjel a rendezvénynaptárban", """SRE: latencia, forgalom, hibák, telítettség. Címke az útvonal mintája és az állapotosztály – különben minden rendezvény új idősor. A 0,5 s vödörhatár, hogy a 95. percentilis az NFR-01 küszöbén pontos legyen. A végpont csak tokennel olvasható.""")
d.tablazat(s, ["Aranyjel", "Metrika", "Riasztás"], [["Forgalom", "rn_keresek (módszer, minta, osztály)", "—"], ["Hiba", "rn_keresek{osztaly=\"5xx\"}", "> 5% 10 percig"], ["Latencia", "rn_keres_ido_masodperc (hisztogram)", "p95 > 0,5 s 15 percig (NFR-01)"], ["Telítettség", "rn_kimeno_legregebbi_masodperc", "> 30 perc 5 percig"]], y=2.6, oszlop=[2.4, 5.0, 4.05], meret=12.5, sormag=0.5)
d.kulcs(s, "A telítettség itt a kimenő értesítések sora – a processzor közben szinte tétlen.", y=5.3)

s = d.tartalom("03 · Riasztás", "Tünetre, időtartammal, teendővel", """Jó riasztás: tünetre szól, nem feltételezett okra; kevés van belőle; a for időtartam kiszűri a pillanatnyi kiugrást; és egy ember tudja, mit kell tennie. A küszöbök technikai javaslatok – a szolgáltatási szint a termékgazda döntése (K-16).""")
d.kod(s, "uzemeltetes/riasztasok.yml (részlet)", ["- alert: RnKimenoSorAkadozik", "  expr: rn_kimeno_legregebbi_masodperc > 1800", "  for: 5m", "  annotations:", '    summary: "A legrégebbi függő értesítés', '      30 percnél régebben vár."', '    teendo: "R4 – Akadozik az értesítések küldése"'], h=3.4, meret=12.5)
d.oldalkartya(s, "Szabály és kézikönyv együtt", ["teszt: minden szabály létező metrikára épül", "teszt: a teendő szerepel a docs/uzemeltetes.md-ben", "így nem szakadnak el egymástól"], h=3.4)

d.szakasz("04", "Üzemeltetés ágenssel", "Miben segít az ágens – és hol a határ?",
          ["Naplót elemeztet és incidensjelentést vázoltat", "Csak olvasó ütemezett ellenőrzést állít be", "Éles hozzáférést nem ad"], "Szakasznyitó.")

s = d.tartalom("04 · Határ", "Az ágens olvas és javasol", """Okok: a telepítés és a visszaállítás döntés, emberi felelősséggel; és a napló tartalmát részben kívülről érkező adat alakítja – egy éles joggal felruházott ágens támadási felület volna. Az ütemezett ellenőrzés titok és jogosultság nélkül fut (permissions: {}).""")
d.tablazat(s, ["Az ágens az üzemeltetésben…", "Szabad?"], [["átnézett naplórészletet elemez, hipotézist javasol", "igen"], ["incidensjelentést vázol a sablonból", "igen, ember átnézi"], ["nyilvános végpontokat ellenőriz ütemezetten", "igen, csak olvasva"], ["javítást ír pull requestben", "igen, a kapukon át"], ["éles adatbázis, titok, telepítési jog", "nem"], ["éles migráció, visszaállítás, adatjavítás", "nem"]], y=2.6, oszlop=[7.4, 4.05], meret=12.5, sormag=0.46)

s = d.tartalom("04 · Incidens", "Előbb a hatás, aztán az ok", """Egy ember átveszi az irányítást; visszaállítás vagy kikapcsolás; csak utána okkeresés; végül hibáztatás nélküli utólagos elemzés. Ha személyes adat sérülhetett: azonnal az adatvédelmi tisztviselő – a GDPR 33. cikke szerint a hatósági bejelentés lehetőleg 72 órán belül.""")
d.folyam(s, [("1 Észlelés", "riasztás vagy bejelentés"), ("2 Irányítás", "egy incidensfelelős"), ("3 Enyhítés", "visszaállítás, kikapcsolás"), ("4 Ok", "napló, kérésazonosító, ágens"), ("5 Elemzés", "sablon, teendők PR-ben")], y=2.5, h_fej=0.62, h_test=1.3, meret=12)
d.kulcs(s, "Mintaprompt: idővonal, hipotézis naplósorral, hiányzó adat megnevezése – parancs nélkül.", y=4.9)

d.szakasz("05", "Mentés, költség, megfelelés", "Visszaállítható-e az adat, mennyibe kerül, mit követel a jog?",
          ["Kipróbálja a visszaállítást", "Kordában tartja a költséget", "Felismeri, mi nem a fejlesztő döntése"], "Szakasznyitó.")

s = d.tartalom("05 · Mentés", "A mentés értékét a visszaállítás bizonyítja", """RPO: mennyi adat veszhet el; RTO: mennyi ideig áll a rendszer. PaaS-en a felügyelt PostgreSQL időpontra visszaállítást ad. A virtuális gépen egy Compose-szolgáltatás készít napi logikai mentést, törlés nélkül (K-17) – a mappát a gépen kívülre is másolni kell. A GDPR 32. cikke a kellő időben való visszaállítást és a rendszeres tesztelést is kéri.""")
d.folyam(s, [("1 Mentés", "pg_dump -Fc, sorszámok"), ("2 Visszaállítás", "ideiglenes adatbázisba"), ("3 Összevetés", "sorok és séma"), ("4 Idő", "az RTO becslése")], y=2.95, h_fej=0.62, h_test=1.2, meret=12.5)
d.kulcs(s, "A CI minden futáskor lefuttatja; élesben havonta ember, a próbanaplóba jegyezve.", y=4.9)

s = d.tartalom("05 · Megfelelés", "Ami nem a fejlesztő döntése", """A termékgazda három kérdést döntött el; a K-17-ből új kérdés következett. A GDPR 5. cikke szerint személyes adat csak a cél eléréséhez szükséges ideig tárolható azonosítható formában – az örökre megőrzött mentésben a törölt adat is megmarad. A fejlesztő ezt nem dönti el, de nem is hallgatja el.""")
d.kartyak(s, [("K-15 Platform", ["döntés: virtuális gép", "a helye nem szempont"]),
              ("K-16 Szolgáltatási szint", ["döntés: nem üzemkritikus", "nincs ügyelet, egyszerű marad"]),
              ("K-17 Mentés", ["döntés: örökre megőrizzük", "napi pg_dump, törlés nélkül"]),
              ("K-18 Nyitott", ["törölt személyes adat a mentésben", "**termékgazda, adatvédelmi tisztviselő**"])], y=2.6, h=2.6, szin=[KEK, NARANCS, ZOLD, TURKIZ], meret=12)
d.kulcs(s, "Ha a döntés megőrzési időt ír elő, a mentési szolgáltatás egy sorral kiegészíthető.", y=5.45)

s = d.tartalom("Zárás", "A módszer hét lépésben", "A kézikönyv összefoglaló dobozából.")
lep = [("1 Modell", "a felépítéshez"), ("2 Leírás kódként", "titok nélkül"), ("3 Biztonságos sorrend", "migráció, ready"), ("4 Négy aranyjel", "napló, metrika"),
       ("5 Riasztás teendővel", "tünetre, időtartammal"), ("6 Ágens: olvas", "éles jog nélkül"), ("7 Kipróbált visszaállítás", "költség, megfelelés")]
d.folyam(s, lep[:4], y=1.45, h_fej=0.62, h_test=1.15, meret=12)
d.folyam(s, lep[4:], y=3.45, h_fej=0.62, h_test=1.15, meret=12, szinek=[TURKIZ, ZOLD, KEK])
d.kulcs(s, "Az élesben futó rendszert nem az ágens tartja életben – de jól segít megérteni.", y=5.5)

s = d.tartalom("Zárás", "Ellenőrző kérdések", """Megoldások: 1. A munkás folyamatosan fut. 2. Élő vs. kiszolgálhat; az adatbázis-hiba ne indítson újra. 3. Egyszer, ellenőrzötten; bukáskor a régi fut. 4. Idősorok száma, személyes adat. 5. A szűk keresztmetszet a kimenő sor. 6. Tünet, időtartam, teendő – teszttel összekötve. 7. Felelősség és manipulálható bemenet. 8. Hogy visszaállítható, és mennyi idő alatt.""")
d.oldalkartya(s, "Gondold végig", ["Miért nem szerver nélküli?", "health vagy ready?", "Miért a telepítés előtt a migráció?", "Miért útvonalminta?", "Mi itt a telítettség?", "Mitől jó egy riasztás?", "Miért nincs éles jog az ágensnél?", "Mit bizonyít a visszaállítási próba?"], x=0.95, y=1.45, w=11.45, h=4.15, meret=14)
d.kulcs(s, f"Önellenőrző teszt: {WEB}/oktatas/tesztek/15.html", y=5.8)

s = d.tartalom("Zárás", "A 15. gyakorlat", f"Gyakorlat: {WEB}/gyakorlat/laborok/15-felho.html · Kiindulás: m15-start · Minta: m15-kesz", lead="Hat feladat a specifikációtól a visszaállítási próbáig.")
d.kartyak(s, [("1 SPEC 004", ["interjú, nyitott kérdések"]), ("2 Élő, kész, napló", ["ready, JSON, kérésazonosító"]), ("3 Metrika, riasztás", ["aranyjelek, promtool"]), ("4 Leírás", ["render.yaml, majd virtuális gép"]), ("5 Incidens", ["leálló levelezés, ágens"]), ("6 Visszaállítás", ["próba, próbanapló"])], y=1.95, h=2.6, meret=12, cimmeret=13)
d.kulcs(s, "Leadandó: zöld CI, kitöltött incidenselemzés, a visszaállítási próba eredménye.", y=4.85)

s = d.tartalom("Források", "Fő források", "A teljes irodalomjegyzék a kézikönyv Irodalom fejezetében.")
d.tb(s, 0.95, 1.4, 11.45, 4.8, ["Beyer et al. (szerk.): Site Reliability Engineering (2016) · Wiggins: The Twelve-Factor App (2011)", "OpenTelemetry: Signals · Prometheus: Alerting rules (2026)",
     "Render: Blueprint YAML Reference; Render Postgres Recovery and Backups (2026)", "Az (EU) 2016/679 rendelet (GDPR) 5., 32. és 33. cikke",
     "Mintaprojekt: specs/004-uzemeltetes, docs/adr/0008-uzemeltetes.md, docs/uzemeltetes.md, compose.eles.yaml, uzemeltetes/ (m15-dontesek)"], meret=13, ter=5)

d.ment(KI / "15-felho.pptx")
print("kész:", len(d.prs.slides), "dia")
