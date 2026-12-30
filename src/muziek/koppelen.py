"""Namen gelijk maken, zodat we bronnen kunnen koppelen.

Waarom: Jamendo levert geen MBID. We koppelen daarom op artiest + titel. Dat
lukt alleen als "Don't Stop!" en "dont stop" hetzelfde worden.
"""

import re
import unicodedata

APOSTROFS = "'\u2018\u2019\u02bc`\u00b4"


def normaliseer_naam(naam: str | None) -> str | None:
    """Maak een artiest- of titelnaam klaar om te vergelijken.

    Stappen, in deze volgorde:
    1. apostrofs weg, zodat "don't" één woord blijft: "dont";
    2. Unicode gelijk maken (NFKC), want "é" kan op twee manieren zijn opgeslagen;
    3. kleine letters;
    4. andere leestekens worden een spatie: "AC/DC" wordt "ac dc";
    5. dubbele spaties weg.

    Accenten blijven staan: "Beyoncé" en "Beyonce" zijn dus NIET gelijk. Zo
    koppelen we minder snel twee verschillende artiesten. Het kost wel matches.

    Geeft None als er niets overblijft. Anders zouden twee lege namen matchen.
    """
    if naam is None:
        return None
    tekst = "".join(teken for teken in naam if teken not in APOSTROFS)
    tekst = unicodedata.normalize("NFKC", tekst).casefold()
    tekst = "".join(
        " " if unicodedata.category(teken).startswith("P") else teken for teken in tekst
    )
    tekst = re.sub(r"\s+", " ", tekst).strip()
    return tekst or None
