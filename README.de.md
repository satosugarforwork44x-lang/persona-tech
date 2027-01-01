# persona-tech

[日本語](README.md) · [English](README.en.md) · **Deutsch**

Ein Skill, mit dem man quellenbasierte Personas von Ingenieurinnen und Ingenieuren (Konstruktion, Berechnung, Versuch, Qualität) und UX-Fachleuten erstellt und damit die schwer bedienbaren Stellen technischer Websites und Anwendungen findet und priorisiert – auf Grundlage gemessener Fakten. Geeignet für CAE- und Berechnungswerkzeuge, Messdatenanalyse, Dateikonverter, Dashboards, technische Dokumentation und interne Entwicklungsabläufe.

Er hat dieselbe Form wie der Schwester-Skill [persona-validation](https://github.com/satosugarforwork44x-lang/persona-validation) (allgemeine Nutzerinnen und Nutzer), angepasst an technische Werkzeuge. [persona-biz](https://github.com/satosugarforwork44x-lang/persona-biz), der Business Cases prüft, nutzt diese Archetypen für sein technisches Gremium.

## Was es bringt

- **Viele Blickwinkel**: Aus 188 Vorlagen werden nur passende Personen gewählt. Beispiele: 51 für ein Werkzeug nur für Konstrukteure, 95 für ein Hochschullabor, 99 für ein Rechenwerkzeug, 133 für ein Kunden-SaaS
- **Weniger Tokens**: Bildschirmfakten zählt ein Skript, gelesen wird nur das Ergebnis. Bekannte Web-App 2048: 61.277 Zeichen Quelltext, 1.515 Zeichen Messung (etwa 2,5 %)
- **Wiederholbar**: Die Auswahl folgt festen Regeln, gleiche Antworten ergeben gleiche Personen (für alle 4 Beispielprofile zweimal geprüft). Auch die Messung stimmte überein

Wie gemessen wurde: [docs/EFFECTS.md](docs/EFFECTS.md) (gemessen am 2027-01-01)

## Was er macht

| Schritt | Inhalt |
|---|---|
| App-Profil erfassen und Personas auswählen | 21 Fragen (Japanisch, Englisch, Deutsch) beantworten; nur die passenden der 188 Personas werden ausgewählt. Der Bericht nennt, was weggelassen wurde und was weitere Antworten hinzufügen würden. Ein Werkzeug nur für Konstrukteure erhält 51, ein regulierter Kundendienst 133 (die vier Beispielprofile) |
| Personas erstellen | Rolle und Gewicht, Fachkompetenz, Vertrautheit mit diesem Werkzeug, Entwicklungsphase (sechs Phasen), Motiv (Leistung, Einfluss, Zugehörigkeit), Sprache (Japanisch, Englisch, Deutsch), Gerät und Breite, Eingabeart (Maus, nur Tastatur, Screenreader, 200 % Zoom), eigene Daten vorhanden oder nicht |
| Bildschirme messen | Anzahl der Felder, Schaltflächen und Reiter, deaktivierte Elemente ohne Begründung, Hilfe nur per Mauszeiger, Satzlänge, Katakana-Anteil, unerklärte Abkürzungen, leere Bildschirme, Überlauf und abgeschnittene Beschriftungen, Tastaturfokus (3 Sprachen × 2 Breiten) |
| Aufgaben im echten Produkt durchspielen | Jede Persona arbeitet so, wie sie es täte (Sprache, deutsches Dezimalkomma, eigene Daten oder Beispiel), und die Erwartungen werden geprüft |
| Priorisieren | Für jedes Problem (K1–K27): betroffene Personas und die Summe ihrer Gewichte (Punktzahl), getrennt nach Nutzung und Missbrauchsrisiko. Annahmentabelle zuerst; bestandene Prüfungen und Grenzen werden mit berichtet |
| Vorlage mit 188 Personas | Konstruktion, Berechnung, Versuch, Werkstoffe, Elektrik, Management, UX und Randkontexte, dazu Quereinsteiger, Fachexperten, Studierende, Professoren, IT und Daten, Governance, Recht, Fertigung, Kunden, Arbeitssituation und Körper, Reaktionen und Widerstand (Kritiker, Vergleich mit dem Altsystem, Trittbrettfahrer …) und Fehlgebrauch (Eingaben drehen, bis die Prüfung passt, Ergebnisse in eine KI kopieren …); Bezeichnungen auf Japanisch, Englisch und Deutsch |

## Grundsätze

- Personas sind **Menschen zum Testen**, keine Werbeporträts.
- **Zuerst gemessene Fakten, dann Personas.** Kein Problem wird allein aus der Meinung einer Persona abgeleitet (Matthews et al. 2012).
- Ingenieurinnen und Ingenieure unterscheiden sich auch innerhalb einer Berufsbezeichnung (Ferguson et al. 2017). Personas unterscheiden sich nach Fachkompetenz, Entwicklungsphase, Motiv und Sprache statt nach Persönlichkeit.
- Jede Zahl hat eine Quelle; alles ohne Quelle wird als Annahme gekennzeichnet. Auch Gewichte und Schwellenwerte sind Annahmen.
- **Nicht alle auf einmal.** Zuerst das App-Profil erfassen, dann nur mit den passenden Personas prüfen (`references/app_profile.md`).
- Personas für Reaktionen, Widerstand und Fehlgebrauch sind Analogien aus der Forschung zu sozialen Dilemmata. Sie werden nie realen Kolleginnen und Kollegen zugeordnet; Kritik wird zuerst als Testfall behandelt (`references/resistance.md`).
- Keine Persona beruht auf einer realen Person (man selbst, Kolleginnen und Kollegen, Kunden, Zulieferer). Echte interne Daten gehören nicht in Tests, Bildschirmfotos oder Berichte.

## Verwendung

Um Rollen aus Nutzerforschung zu bilden, zuerst Design-Personas mit [persona-builder](https://github.com/satosugarforwork44x-lang/persona-builder) erstellen und mit `export_spec.py --target tech` exportieren. Jedes Ziel bringt eine Prüfmarke mit, die der Adapter vom Bildschirm lesen können muss („Adapter markers“ in `references/persona_schema.md`).


Als Skill: Diesen Repository-Ordner in Claude als Skill hinzufügen (`SKILL.md` ist der Einstieg).

Nur die Skripte:

```bash
pip install playwright && playwright install chromium
python3 scripts/check_docs.py      # README und SKILL stimmen mit dem Repository überein (Pfade, Anzahlen)
cd examples && ./selftest.sh        # alles mit der Demo durchspielen (Berichte in /tmp/pt-selftest)
```

Für das eigene Produkt:

1. App-Profil erfassen: Fragen mit `python3 scripts/profile_app.py --questions --lang de` ansehen und `profile.json` schreiben (Muster in `examples/profiles/`)
2. `python3 scripts/profile_app.py profile.json -o selection.json --md SELECTION.md --spec spec.json` (wer passt, und ein Spec-Gerüst)
3. Aufgaben und Erwartungen aus der passendsten Vorlage in `examples/presets/` in `spec.json` ergänzen, dann `python3 scripts/make_personas.py spec.json --edge edge.json -o personas.json`
4. `python3 scripts/ux_scan.py --base URL --routes-file routes.json --locale ja-JP --locale en-US --locale de-DE --tabs -o scan.json`
5. `adapter.py` für das eigene Produkt schreiben (`examples/adapter_demo.py` ist das Muster)
6. `python3 scripts/run_tasks.py personas.json adapter.py --base URL --json runs.json -o RUN.md` (mit `--control` erneut ausführen: das Produkt wird absichtlich verfälscht, um zu sehen, ob die Erwartungen es bemerken)
7. `python3 scripts/score.py personas.json scan.json --facts facts.json --runs runs.json --review review.json -o SCORE.md` (Probleme, Bestandenes, Ungeprüftes, Vorhersagen, Entscheidungen)

## Inhalt

| Pfad | Inhalt |
|---|---|
| `docs/EFFECTS.md` | Wie die Wirkung gemessen wurde, und die Ergebnisse |
| `SKILL.md` | Vorgehen und Regeln |
| `references/persona_schema.md` | Felder einer Persona (Ebenen Rolle, Persona, Messdaten); von Hand zu schreibende Rand-Personas |
| `references/app_profile.md` | Fragen zum App-Profil (Japanisch, Englisch, Deutsch) und die Regeln, nach denen Personas ausgewählt werden |
| `references/roster.md` | 188 Personas (Japanisch, Englisch, Deutsch) |
| `references/resistance.md` | Personas für Reaktionen, Widerstand und Fehlgebrauch, die zugrunde liegende Forschung zu sozialen Dilemmata und was das Produkt braucht |
| `references/issues.md` | Problemcodes K1–K27, Messung, Schwellenwerte, Betroffene |
| `references/expertise.md` | Fachkompetenz, Entwicklungsphase, Motiv, Vielfalt der Ingenieure |
| `references/language.md` | Japanisch, Englisch und Deutsch: Lesegeschwindigkeit, Lesbarkeit, Dezimaltrennzeichen, lange Komposita |
| `references/domains.md` | Ausgangspunkte je Produkttyp (CAE, Rechner, Messung, Konverter, Dashboard, Dokumentation, Ablauf, Versuchsplanung) |
| `references/assumptions.md` | Annahmen und Quellen |
| `references/pitfalls.md` | Stolpersteine (Sprache des Headless-Browsers, Dezimalkomma, verborgene Reiter, echte Daten in Tests u. a.) |
| `references/verification.md` | Die Prüfung selbst prüfen: Vorhersagen zuerst, Kontrolllauf, Stichproben, stellvertretend getroffene Entscheidungen |
| `references/report.md` | Vorlage für Bericht und ToDo |
| `references/bibliography.md` | Literatur (PDFs aus urheberrechtlichen Gründen nicht enthalten) |
| `scripts/` | Auswählen, Erzeugen, Messen, Aufgaben, Punktzahl (Python; Auswahl, Erzeugung und Punktzahl nur mit der Standardbibliothek) |
| `examples/roster.json` | Die 188 Personas, maschinenlesbar (mit Anwendungsbedingungen, Haltung, Reaktion und Gegenmaßnahme) |
| `examples/profiles/` | Vier Beispiel-App-Profile (nur Konstrukteure bis regulierter Kundendienst) |
| `examples/presets/` | Vorlagen für die acht Produkttypen |
| `examples/` | Eine kleine dreisprachige Demo (ein Rechner für die Durchbiegung eines Kragbalkens mit zwei absichtlichen Schwächen), Spezifikation, Adapter, Bildschirmliste, von Hand geprüfte Fakten, Rand-Personas und ein Selbsttest |

## Als Claude-Skill installieren

```bash
python3 scripts/build_skill.py          # prüft SKILL.md und schreibt dist/persona-tech.skill
python3 scripts/build_skill.py --check  # nur prüfen
```

- **Claude (App)**: `dist/persona-tech.skill` als Skill hinzufügen, sofern Ihre Organisation Uploads erlaubt. Ein Skill gleichen Namens wird vollständig ersetzt.
- **Claude Code**: entpacken und den Ordner `persona-tech/` nach `~/.claude/skills/` (persönlich) oder in `.claude/skills/` eines Projekts legen.
- Geprüft wird: `name` aus Kleinbuchstaben, Ziffern und Bindestrichen, höchstens 64 Zeichen; `description` höchstens 1.024 Zeichen, ohne spitze Klammern. `.git`, `dist` und Caches werden nicht gepackt.

## Grenzen

- Personas ersetzen keine echten Nutzerinnen und Nutzer. Zur Bestätigung 3–5 echte Personen vor und nach einer Änderung dieselben Aufgaben erledigen lassen.
- Gemessen werden nur die geöffneten Bildschirme und Reiter. Bildschirme nach einer Berechnung brauchen Schritte in der Bildschirmliste oder im Adapter.
- Punktzahlen hängen von Gewichten und Schwellenwerten ab. Die Sensitivitätsprüfung (`references/assumptions.md`) gehört in den Bericht.

## Lizenz

MIT (siehe `LICENSE`). Die in `references/bibliography.md` genannten Artikel sind nicht enthalten.
