# data/

De data staat **niet** in git. Alleen dit bestand wordt gecommit. De mappen ontstaan als je de extractie draait.

```
data/
├── README.md        # dit bestand
├── raw/             # ruwe antwoorden van de bronnen, nooit aanpassen
│   ├── jamendo/
│   ├── musicbrainz/
│   ├── lastfm/
│   ├── coverart/
│   └── discogs/     # masters-dump, ca. 600 MB gezipt
├── intermediate/    # opgeschoond en gecontroleerd, per bron
└── curated/         # eindtabel tracks_verrijkt (Parquet en SQLite)
```

## Afspraken

- Zet de ophaaldatum in de bestandsnaam of map, bijvoorbeeld `raw/jamendo/2027-01-04/pagina_001.json`.
- Pas ruwe bestanden nooit aan. Is er een fout in de bewerking? Verbeter dan de code en draai opnieuw.
- Bewaar geen API-sleutel in ruwe bestanden, ook niet in een opgeslagen URL.
- De Discogs-dump download je zelf van [data.discogs.com](https://data.discogs.com).
- Kleine voorbeelden om te testen zonder internet staan in `tests/fixtures/`. Die mogen wel in git, zolang de licentie het toestaat en er geen onnodige persoonsgegevens in staan.
- We verwijderen alle data na de beoordelingsperiode van het vak.

Controle: `git status` mag niets uit `data/` tonen, behalve dit bestand.
