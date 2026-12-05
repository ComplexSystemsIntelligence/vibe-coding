# Fejlesztői készlet – Claude Code-plugin

A *Vibe coding és hatékony szoftverfejlesztés MI-ágensekkel* (Pannon Egyetem) nyílt tankönyv pluginja. A könyv munkafolyamatát (specifikáció → terv → TDD → átnézés → kiadás) skillekbe, alágensekbe és sablonokba csomagolja.

## Telepítés

```bash
claude plugin marketplace add ComplexSystemsIntelligence/vibe-coding
claude plugin install fejlesztoi-keszlet@vibe-coding
```

Helyi kipróbáláshoz: `claude --plugin-dir ./eszkoztar/fejlesztoi-keszlet`.

## Tartalom

| Elem | Típus | Mire való | Fejezet |
|---|---|---|---|
| `/fejlesztoi-keszlet:spec-interview` | skill | interjúból SPEC.md | 6. |
| `/fejlesztoi-keszlet:spec-review` | skill + `spec-reviewer` alágens | a specifikáció független átnézése | 6. |
| `/fejlesztoi-keszlet:plan-from-spec` | skill | SPEC → PLAN + TASKS | 7. |
| `/fejlesztoi-keszlet:adr-new` | skill | architekturális döntésnapló | 7. |
| `/fejlesztoi-keszlet:tdd-step` | skill | egy lépés piros–zöld–átszervezés ciklusban | 8., 12. |
| `/fejlesztoi-keszlet:pr-ready` | skill | ellenőrzés PR előtt, PR-leírás | 5., 13. |
| `/fejlesztoi-keszlet:release-notes` | skill | kiadási jegyzet | 14. |
| `code-reviewer`, `test-writer`, `security-reviewer` | alágens | független átnézés, tesztírás, biztonság | 12–13. |
| `templates/` | sablonok | CLAUDE.md, SPEC, PLAN, TASKS, ADR, PR | A. függelék |

A skillek többségét csak kézzel lehet indítani (`disable-model-invocation: true`), mert a munkafolyamat lépéseiről az ember dönt. Licenc: MIT.
