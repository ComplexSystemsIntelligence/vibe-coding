# Rendezvénynaptár
Egyetemi rendezvénynaptár: FastAPI + PostgreSQL backend, React + TypeScript frontend.
Részletek: @README.md · Architektúra: @docs/architektura.md · Alapelvek: @docs/alapelvek.md

## Parancsok
- Fejlesztői környezet: `make dev-up` (PostgreSQL konténerben)
- Backend tesztek: `make test-api` · egy fájl: `uv run pytest tests/api/test_x.py`
- Frontend tesztek: `make test-web` · végponttól végpontig: `make e2e`
- Kódelemzés és típus: `make lint` — minden változtatássorozat után futtasd

## Munkarend
- Új funkció előtt: specs/<id>/SPEC.md és PLAN.md (/fejlesztoi-keszlet:spec-interview)
- Kis lépések; lépésenként zöld teszt és commit; Conventional Commits REQ-hivatkozással
- Ág: feature/<id>-<rovid-nev>; a main ágra közvetlenül soha
- Pull request előtt: /fejlesztoi-keszlet:pr-ready

## Konvenciók (csak az eltérések)
- Backend: szolgáltatásréteg az app/services/ alatt; útvonalban nincs üzleti logika
- Személyes adat (név, e-mail) soha nem kerül naplóba

## Buktatók
- A web/src/api/gen/ generált kód, ne szerkeszd (`make api-client`)
- Időpontok: tárolás UTC-ben, megjelenítés Europe/Budapest zónában

## SPEC.md {#sec-sablon-spec}

A specifikáció a *mit és miért* kérdésére felel ([-@sec-spec-dokumentum]. szakasz). A szögletes zárójeles betű a MoSCoW-prioritás: M (must), S (should), C (could); a *won't* tételek a Nem cél szakaszba kerülnek.

