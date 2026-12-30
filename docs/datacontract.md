# Datacontract `tracks_verrijkt`

- **Eén rij is:** één Jamendo-track
- **Unieke sleutel:** `jamendo_track_id`
- **Opslag:** Parquet (één bestand per `run_id`) en SQLite
- **Laden:** upsert op de sleutel, zodat een tweede run geen dubbele rijen geeft
- **Status:** opzet. De velden uit het plan van aanpak liggen vast; velden met *voorstel* zijn nieuw en moet het team nog goedkeuren.

## Wat betekent leeg?

| Waarde | Betekenis |
|---|---|
| `null` | de bron leverde dit niet, of er is geen match |
| `false` bij `heeft_hoesart` | we hebben de bron gevraagd en er is geen hoes |
| `null` bij `heeft_hoesart` | niet gevraagd, want er is geen MusicBrainz-match |

Vul een ontbrekende meting nooit met 0.

## Algemeen

| Veld | Type | Leeg? | Uitleg |
|---|---|---|---|
| `jamendo_track_id` | tekst | nee | sleutel |
| `track_mbid` | tekst | ja | alleen bij een MusicBrainz-match |
| `artiest_naam` | tekst | nee | |
| `titel` | tekst | nee | |
| `album` | tekst | ja | nodig voor deelvraag 2 |
| `releasejaar` | geheel getal | ja | nodig voor deelvraag 1 |
| `genre_jamendo` | lijst van tekst | ja | een track kan meer genres hebben |
| `genre_musicbrainz` | tekst | ja | apart bewaren, niet samenvoegen |
| `genre_discogs` | tekst | ja | apart bewaren, niet samenvoegen |
| `licentie` | tekst | nee | vaste waarden, zoals `cc-by` en `cc-by-sa` |
| `match_status_<bron>` | tekst | nee | gematcht of niet gematcht |
| `ophaaldatum_<bron>` | datum en tijd | alleen als de bron niet is bevraagd | voor lineage |
| `run_id` | tekst | nee | in welke run de rij is gemaakt |

## Populariteit

| Veld | Type | Leeg? | Uitleg |
|---|---|---|---|
| `jamendo_populariteit` | getal | ja | luisterstatistieken van Jamendo |
| `listener_count`, `playcount` | geheel getal | ja | Last.fm; vertekend richting bekende artiesten |

## Audio

| Veld | Type en eenheid | Leeg? | Uitleg |
|---|---|---|---|
| `duur_seconden` | geheel getal, seconden | nee | |
| `tempo_bpm` | getal, BPM | ja | geldig tussen 40 en 220 |
| `rms_energie` | getal | ja | meet ook hoe hard de track is opgenomen |
| `spectral_centroid_hz` | getal, Hz | ja | hangt af van de samplerate |
| `spectral_centroid_rel` | getal, 0 tot 1 | ja | *voorstel:* centroid gedeeld door de helft van de samplerate (week 13) |

## Tekst

| Veld | Type | Leeg? | Uitleg |
|---|---|---|---|
| `artiest_bio` | tekst | ja | opgeschoond, zonder persoonsgegevens |
| `bio_tekens` | geheel getal | ja | |
| `bio_taal` | tekst | ja | *voorstel* |
| `bio_woordenrijkdom` | getal, 0 tot 1 | ja | *voorstel:* verschillende woorden gedeeld door alle woorden |
| `bio_sentiment` | getal | ja | *voorstel;* methode nog kiezen |

*Voorstel:* TF-IDF bewaren we in een aparte tabel met een sleutel, omdat het veel kolommen zijn (week 11).

## Beeld

| Veld | Type | Leeg? | Uitleg |
|---|---|---|---|
| `hoes_url` | tekst | ja | 500px-versie |
| `heeft_hoesart` | ja/nee | ja | zie boven |
| `hoes_is_grijs` | ja/nee | ja | *voorstel:* anders lijkt kleurverschil 0 een echte meting (week 12) |
| `hoes_helderheid` | getal, 0 tot 1 | ja | *voorstel* |
| `hoes_contrast` | getal | ja | *voorstel* |
| `hoes_kleurrijkheid` | getal | ja | *voorstel* |
| `hoes_blauw_min_rood` | getal, -1 tot 1 | ja | *voorstel:* koele of warme kleuren (week 12) |
| `hoes_randen` | getal, 0 tot 1 | ja | *voorstel:* druk of rustig beeld |

## Nog beslissen

- Voor welke velden geldt het acceptatiecriterium "minimaal 90% compleet"? Met 23,5% dekking in MusicBrainz kan dat niet voor alle metadatavelden.
- Gebruiken we ook hoezen van Jamendo? Zo ja, dan is een veld `hoes_bron` nodig.
