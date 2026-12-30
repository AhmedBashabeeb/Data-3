# CLAUDE.md

Regels en context voor iedereen die aan deze repo werkt: teamleden en Claude Code.

## Project

Data III (ADS&AI, De Haagse Hogeschool). We bouwen een reproduceerbare datapipeline over muziek met een Creative Commons-licentie, met Jamendo als basis en MusicBrainz, Last.fm, Cover Art Archive en Discogs als aanvulling.

De hoofdvraag staat in [README.md](README.md). De velden van de eindtabel staan in [docs/datacontract.md](docs/datacontract.md).

## Doelen

1. **Vijf werkende bronnen:** elke extractie heeft een time-out, begrensde retries, paginatie en logging, en vergelijkt het aantal records met wat de bron meldt.
2. **Drie modaliteiten:** zinvolle features uit audio, tekst en beeld. De docent vond tekst mager en beeld nog niet voldoende.
3. **Eén eindtabel:** één rij per `jamendo_track_id`. Een tweede run geeft geen dubbele rijen.
4. **Aantoonbare kwaliteit:** automatische controles, met geslaagde én bewust falende tests.
5. **Reproduceerbaar:** een beoordelaar kan alles draaien in een nieuwe omgeving, ook als een bron niet bereikbaar is.
6. **Iedereen begrijpt alles:** de eindtoets gaat ook over code van teamgenoten.

## Teamregels

- **Nooit direct op `main` werken.** `main` verandert alleen via een pull request die is gemerged.
- **Eén branch per taak**, met de naam `taak/korte-omschrijving` (kleine letters, koppeltekens), bijvoorbeeld `taak/beeldfeatures`.
- **Alles via een pull request met review.** Minstens één teamgenoot keurt de PR goed. Je merget je eigen PR niet zonder review.
- **Geen data, sleutels of `.env` committen.** Staat een sleutel toch in git? Trek hem in bij de aanbieder en maak een nieuwe. Verwijderen is niet genoeg.
- **Geen notebook-outputs committen.** nbstripout haalt ze weg; installeer het na het clonen.
- **Eén persoon per notebook.** Git kan twee versies van een notebook niet goed samenvoegen.
- **AI gebruikt? Schrijf het in** [docs/ai-logboek.md](docs/ai-logboek.md). Lever alleen code in die je zelf kunt uitleggen.
- Begin elke taak met een `git pull` op `main`.
- Kleine, duidelijke commits met een beschrijvende boodschap in het Nederlands. Iedereen commit zelf het eigen werk.

### Voorstel voor reviewers

| Werk van | Reviewer | GitHub-naam reviewer |
|---|---|---|
| Tonna | Ahmed | `AhmedBashabeeb` |
| Ahmed | Malak | `malakje` |
| Malak | Ghadeer | `ghadeertjuee` |
| Ghadeer | Tonna | `TonnaTekle` |

## Afspraken voor code

- Packages beheren we alleen met uv: `uv add <package>`. Commit daarna `pyproject.toml` en `uv.lock`.
- Paden komen uit `muziek.config`, nooit een vast pad van je eigen laptop.
- Bewaar eerst het ruwe antwoord in `data/raw/`, pas daarna bewerken.
- **Opschonen en features maken zijn aparte functies.** Zet in de docstring wat de functie doet en waarom.
- Kijkt een stap naar andere rijen, zoals TF-IDF of een gemiddelde? Dan hoort de `fit` in een sklearn `Pipeline`. Ontdubbelen doe je vóór het splitsen.
- Elke `merge` krijgt `validate=` en een rijtelling ervoor en erna.
- `null` en `false` zijn niet hetzelfde. Zie het datacontract.
- Rapporteer bij elk resultaat de dekking.
- Notebooks en documentatie schrijven we in het Nederlands.

## Commando's

Alles draait vanuit de hoofdmap van de repo.

```bash
uv sync                  # omgeving maken of bijwerken
uv run pytest            # tests draaien
uv run jupyter notebook  # Jupyter starten
uv add <package>         # package toevoegen
```
