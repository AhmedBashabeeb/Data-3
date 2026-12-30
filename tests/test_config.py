import pytest

from muziek import config


def test_sleutel_wordt_gelezen(monkeypatch):
    monkeypatch.setenv("TEST_SLEUTEL", " abc ")
    assert config.haal_sleutel("TEST_SLEUTEL") == "abc"


@pytest.mark.parametrize("waarde", [None, "", "   "])
def test_ontbrekende_sleutel_geeft_duidelijke_melding(monkeypatch, waarde):
    if waarde is None:
        monkeypatch.delenv("TEST_SLEUTEL", raising=False)
    else:
        monkeypatch.setenv("TEST_SLEUTEL", waarde)
    with pytest.raises(config.OntbrekendeSleutel, match="TEST_SLEUTEL"):
        config.haal_sleutel("TEST_SLEUTEL")


def test_paden_wijzen_naar_de_hoofdmap():
    assert (config.HOOFDMAP / "pyproject.toml").exists()
    assert config.RAW == config.HOOFDMAP / "data" / "raw"
