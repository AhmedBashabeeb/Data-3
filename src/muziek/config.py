"""Paden en sleutels op één plek.

Waarom: zo staat er nergens een pad van iemands eigen laptop in de code, en
komt een sleutel nooit in git. Sleutels staan in .env (zie .env.example).
"""

import os
from pathlib import Path

from dotenv import load_dotenv

HOOFDMAP = Path(__file__).resolve().parents[2]
RAW = HOOFDMAP / "data" / "raw"
INTERMEDIATE = HOOFDMAP / "data" / "intermediate"
CURATED = HOOFDMAP / "data" / "curated"

# Leest .env als dat bestand bestaat. Echte omgevingsvariabelen gaan voor.
load_dotenv(HOOFDMAP / ".env")


class OntbrekendeSleutel(RuntimeError):
    """Een sleutel of instelling staat niet in .env."""


def haal_sleutel(naam: str) -> str:
    """Geef de waarde van een sleutel, of stop met een duidelijke melding.

    De melding noemt alleen de naam van de sleutel, nooit de waarde.
    """
    waarde = os.environ.get(naam, "").strip()
    if not waarde:
        raise OntbrekendeSleutel(
            f"{naam} ontbreekt. Kopieer .env.example naar .env en vul {naam} in."
        )
    return waarde
