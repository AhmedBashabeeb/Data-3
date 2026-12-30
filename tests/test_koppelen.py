import pytest

from muziek.koppelen import normaliseer_naam


@pytest.mark.parametrize(
    ("ruw", "verwacht"),
    [
        ("Don't Stop!", "dont stop"),
        ("Don\u2019t Stop", "dont stop"),
        ("AC/DC", "ac dc"),
        ("  Twee   spaties ", "twee spaties"),
        ("harde\u00a0spatie", "harde spatie"),
        ("Кино", "кино"),
    ],
)
def test_namen_worden_gelijk(ruw, verwacht):
    assert normaliseer_naam(ruw) == verwacht


def test_e_met_accent_op_twee_manieren_is_gelijk():
    assert normaliseer_naam("caf\u00e9") == normaliseer_naam("cafe\u0301")


def test_andere_artiest_blijft_anders():
    assert normaliseer_naam("Beyoncé") != normaliseer_naam("Beyonce")


@pytest.mark.parametrize("leeg", [None, "", "   ", "!!!"])
def test_lege_naam_wordt_none(leeg):
    assert normaliseer_naam(leeg) is None


@pytest.mark.parametrize("naam", ["Don't Stop!", "AC/DC", "Sigur Rós", "´t Hof", "A … B"])
def test_twee_keer_draaien_verandert_niets(naam):
    een_keer = normaliseer_naam(naam)
    assert normaliseer_naam(een_keer) == een_keer
