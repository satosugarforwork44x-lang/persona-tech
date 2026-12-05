# persona-tech

[日本語](README.md) · [English](README.en.md) · **Deutsch**

Ein Skill, mit dem man quellenbasierte Personas von Ingenieurinnen und Ingenieuren (Konstruktion, Berechnung, Versuch, Qualität) und UX-Fachleuten erstellt und damit die schwer bedienbaren Stellen technischer Websites und Anwendungen findet und priorisiert – auf Grundlage gemessener Fakten. Geeignet für CAE- und Berechnungswerkzeuge, Messdatenanalyse, Dateikonverter, Dashboards, technische Dokumentation und interne Entwicklungsabläufe.

Er hat dieselbe Form wie der Schwester-Skill [persona-validation](https://github.com/satosugarforwork44x-lang/persona-validation) (allgemeine Nutzerinnen und Nutzer), angepasst an technische Werkzeuge.

## Was er macht

| Schritt | Inhalt |
|---|---|
| Personas erstellen | Rolle und Gewicht, Fachkompetenz, Vertrautheit mit diesem Werkzeug, Entwicklungsphase (sechs Phasen), Motiv (Leistung, Einfluss, Zugehörigkeit), Sprache (Japanisch, Englisch, Deutsch), Gerät und Breite, Eingabeart (Maus, nur Tastatur, Screenreader, 200 % Zoom), eigene Daten vorhanden oder nicht |
| Bildschirme messen | Anzahl der Felder, Schaltflächen und Reiter, deaktivierte Elemente ohne Begründung, Hilfe nur per Mauszeiger, Satzlänge, Katakana-Anteil, unerklärte Abkürzungen, leere Bildschirme, Überlauf und abgeschnittene Beschriftungen, Tastaturfokus (3 Sprachen × 2 Breiten) |
| Aufgaben im echten Produkt durchspielen | Jede Persona arbeitet so, wie sie es täte (Sprache, deutsches Dezimalkomma, eigene Daten oder Beispiel), und die Erwartungen werden geprüft |
| Priorisieren | Für jedes Problem (K1–K18): betroffene Personas und die Summe ihrer Gewichte (Punktzahl). Annahmentabelle zuerst; bestandene Prüfungen und Grenzen werden mit berichtet |
| Vorlage mit 100 Personas | Konstruktion, Berechnung, Versuch, Werkstoffe, Elektrik, Management, UX und Randkontexte; Bezeichnungen auf Japanisch, Englisch und Deutsch |

## Grundsätze

- Personas sind **Menschen zum Testen**, keine Werbeporträts.
- **Zuerst gemessene Fakten, dann Personas.** Kein Problem wird allein aus der Meinung einer Persona abgeleitet (Matthews et al. 2012).
- Ingenieurinnen und Ingenieure unterscheiden sich auch innerhalb einer Berufsbezeichnung (Ferguson et al. 2017). Personas unterscheiden sich nach Fachkompetenz, Entwicklungsphase, Motiv und Sprache statt nach Persönlichkeit.
- Jede Zahl hat eine Quelle; alles ohne Quelle wird als Annahme gekennzeichnet. Auch Gewichte und Schwellenwerte sind Annahmen.
- Keine Persona beruht auf einer realen Person (man selbst, Kolleginnen und Kollegen, Kunden, Zulieferer). Echte interne Daten gehören nicht in Tests, Bildschirmfotos oder Berichte.

## Verwendung

Als Skill: Diesen Repository-Ordner in Claude als Skill hinzufügen (`SKILL.md` ist der Einstieg).

Nur die Skripte:

```bash
pip install playwright && playwright install chromium
cd examples && ./selftest.sh        # alles mit der Demo durchspielen (Berichte in /tmp/pt-selftest)
```

Für das eigene Produkt:

1. Die passendste Vorlage in `examples/presets/` wählen und `spec.json` schreiben (Rollen, Anteile, Sprachen, Geräte, Aufgaben, Erwartungen; `"roster": "P001"` nutzt die Vorlage mit 100 Personas)
2. `python3 scripts/make_personas.py spec.json --edge edge.json -o personas.json`
3. `python3 scripts/ux_scan.py --base URL --routes-file routes.json --locale ja-JP --locale en-US --locale de-DE --tabs -o scan.json`
4. `adapter.py` für das eigene Produkt schreiben (`examples/adapter_demo.py` ist das Muster)
5. `python3 scripts/run_tasks.py personas.json adapter.py --base URL --json runs.json -o RUN.md`
6. `python3 scripts/score.py personas.json scan.json --facts facts.json --runs runs.json -o SCORE.md`

## Inhalt

| Pfad | Inhalt |
|---|---|
| `SKILL.md` | Vorgehen und Regeln |
| `references/persona_schema.md` | Felder einer Persona (Ebenen Rolle, Persona, Messdaten); von Hand zu schreibende Rand-Personas |
| `references/roster.md` | 100 Personas (Japanisch, Englisch, Deutsch) |
| `references/issues.md` | Problemcodes K1–K18, Messung, Schwellenwerte, Betroffene |
| `references/expertise.md` | Fachkompetenz, Entwicklungsphase, Motiv, Vielfalt der Ingenieure |
| `references/language.md` | Japanisch, Englisch und Deutsch: Lesegeschwindigkeit, Lesbarkeit, Dezimaltrennzeichen, lange Komposita |
| `references/domains.md` | Ausgangspunkte je Produkttyp (CAE, Rechner, Messung, Konverter, Dashboard, Dokumentation, Ablauf, Versuchsplanung) |
| `references/assumptions.md` | Annahmen und Quellen |
| `references/pitfalls.md` | Stolpersteine (Sprache des Headless-Browsers, Dezimalkomma, verborgene Reiter, echte Daten in Tests u. a.) |
| `references/report.md` | Vorlage für Bericht und ToDo |
| `references/bibliography.md` | Literatur (PDFs aus urheberrechtlichen Gründen nicht enthalten) |
| `scripts/` | Erzeugen, Messen, Aufgaben, Punktzahl (Python; Erzeugung und Punktzahl nur mit der Standardbibliothek) |
| `examples/roster.json` | Die 100 Personas, maschinenlesbar |
| `examples/presets/` | Vorlagen für die acht Produkttypen |
| `examples/` | Eine kleine dreisprachige Demo (ein Rechner für die Durchbiegung eines Kragbalkens mit zwei absichtlichen Schwächen), Spezifikation, Adapter, Bildschirmliste, von Hand geprüfte Fakten, Rand-Personas und ein Selbsttest |

## Grenzen

- Personas ersetzen keine echten Nutzerinnen und Nutzer. Zur Bestätigung 3–5 echte Personen vor und nach einer Änderung dieselben Aufgaben erledigen lassen.
- Gemessen werden nur die geöffneten Bildschirme und Reiter. Bildschirme nach einer Berechnung brauchen Schritte in der Bildschirmliste oder im Adapter.
- Punktzahlen hängen von Gewichten und Schwellenwerten ab. Die Sensitivitätsprüfung (`references/assumptions.md`) gehört in den Bericht.

## Lizenz

MIT (siehe `LICENSE`). Die in `references/bibliography.md` genannten Artikel sind nicht enthalten.
