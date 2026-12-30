# Data 3 – Muziek: geluid, tekst en hoezen van vrije muziek

Groepsproject voor het vak Data III van de opleiding Applied Data Science & AI (De Haagse Hogeschool).

We bouwen een datapipeline voor een (fictieve) playlist-curator bij een platform voor muziek met een Creative Commons-licentie. De pipeline haalt gegevens uit vijf bronnen en maakt daar één tabel van. Daarmee kan de curator kiezen welke opkomende tracks extra aandacht verdienen.

**Hoofdvraag:** In hoeverre hangen audiokenmerken (metadata én kenmerken uit het geluid zelf) en metadata-volledigheid van CC-gelicentieerde Jamendo-tracks samen met hun populariteitsindicatie (Jamendo-luisterstatistieken, waar een match bestaat aangevuld met Last.fm) binnen eenzelfde genre?

**Eén rij in de eindtabel `tracks_verrijkt` is één Jamendo-track** (`jamendo_track_id`).

## Snel starten

Je hebt [git](https://git-scm.com/) en [uv](https://docs.astral.sh/uv/) nodig. De volledige uitleg voor Mac en Windows staat in [docs/werkwijze-git.md](docs/werkwijze-git.md).

```bash
git clone https://github.com/AhmedBashabeeb/Data-3.git
cd Data-3
uv sync                                                  # maakt .venv met Python 3.13 en alle packages
uv run nbstripout --install --attributes .gitattributes  # één keer per clone: geen notebook-outputs in git
```

Maak daarna je eigen `.env` en vul je sleutels in:

- Mac of Git Bash: `cp .env.example .env`
- PowerShell: `Copy-Item .env.example .env`

Controleer of alles werkt:

```bash
uv run pytest
```

## Bronnen

| Bron | Techniek | Wat we eruit halen | Sleutel nodig? | Eigenaar |
|---|---|---|---|---|
| Jamendo | API | tracks, audio, genretags, luisterstatistieken | ja | Malak |
| MusicBrainz | API | metadata en MBID | nee, wel een eigen User-Agent | Malak |
| Last.fm | API | bio's (tekst), luisteraars | ja | Ghadeer |
| Cover Art Archive | API / download | albumhoezen (beeld) | nee | Ahmed |
| Discogs | database (SQL) | genres en styles | nee, maandelijkse dump | Tonna |

Niet elke track staat in elke bron. In de proef van 4 oktober 2026 (98 tracks) had 23,5% een match in MusicBrainz, 75,5% in Last.fm, 17,3% een hoes en 20,4% een match in Discogs op artiestniveau. Bij elk resultaat vermelden we daarom de dekking.

## Mappenstructuur

```
├── README.md                    # dit bestand
├── CLAUDE.md                    # teamregels en projectdoelen
├── pyproject.toml, uv.lock      # packages en vaste versies
├── .python-version              # Python 3.13
├── .env.example                 # welke sleutels je nodig hebt (zonder echte sleutels)
├── .gitattributes               # nbstripout-filter voor notebooks
├── .github/
│   └── pull_request_template.md
├── data/                        # NIET in git, zie data/README.md
│   ├── raw/                     # ruwe antwoorden van de bronnen
│   ├── intermediate/            # opgeschoond, per bron
│   └── curated/                 # de eindtabel
├── src/muziek/
│   ├── config.py                # paden en sleutels
│   └── koppelen.py              # namen gelijk maken om bronnen te koppelen
├── tests/                       # automatische tests
└── docs/
    ├── werkwijze-git.md         # van clonen tot pull request
    ├── planning.md              # planning per lesweek
    ├── datacontract.md          # alle velden van tracks_verrijkt
    ├── besluiten.md             # besluiten, feedback en risico's
    └── ai-logboek.md            # verplicht: wie gebruikte AI waarvoor
```

### Nog te maken

Ieder maakt de bestanden voor het eigen deel. Zo werkt er maar één persoon tegelijk in een bestand en krijgen we weinig conflicten.

| Bestand in `src/muziek/` | Wat het doet | Eigenaar |
|---|---|---|
| `extract_jamendo.py`, `extract_musicbrainz.py` | data ophalen | Malak |
| `extract_lastfm.py` | data ophalen | Ghadeer |
| `extract_coverart.py` | data ophalen | Ahmed |
| `extract_discogs.py` | dump laden en bevragen met SQL | Tonna |
| `audio.py` | audio opschonen en audiofeatures | Malak |
| `tekst.py` | bio's opschonen en tekstfeatures | Ghadeer |
| `beeld.py` | hoezen opschonen en beeldfeatures | Ahmed |
| `metadata.py` | MusicBrainz en Discogs opschonen | Tonna |
| `integratie.py` | bronnen samenvoegen tot `tracks_verrijkt` | Tonna, review Ahmed |
| `kwaliteit.py` | kwaliteitscontroles en rapporten | hele team |
| `pijplijn.py` | start alles met één commando | hele team |

Analyses en experimenten komen in `notebooks/`.

## Samenwerken

- Werk nooit direct op `main`: één branch per taak (`taak/korte-omschrijving`), en alles gaat via een pull request met review.
- Commit nooit data, sleutels of `.env`.
- De volledige regels staan in [CLAUDE.md](CLAUDE.md). Het stappenplan staat in [docs/werkwijze-git.md](docs/werkwijze-git.md).

## Status

- [x] Plan van aanpak: GO op 30-10-2026, met feedback (zie [docs/besluiten.md](docs/besluiten.md))
- [x] Basis van de repository en werkwijze
- [ ] Data ophalen uit alle vijf bronnen
- [ ] Features uit audio, tekst en beeld
- [ ] Eén samengevoegde tabel
- [ ] Kwaliteitscontroles en tests
- [ ] Analyse en rapport

## Team

| Naam | Aandachtsgebied |
|---|---|
| Malak Alshehabi | Jamendo (audio) en MusicBrainz |
| Ghadeer Alhassany | Last.fm (tekst), stakeholders en ethiek |
| Tonna Tekle | Discogs (SQL), bewerken van MusicBrainz en Discogs, koppelen en integratie |
| Ahmed Bashabeeb | Cover Art Archive (beeld), architectuur, datacontract en risico's |

Docent: Pascal van den Bosch.
