"""Tests for the Météo-France Montagne entities."""
import json
from pathlib import Path

import pytest
from homeassistant.components.image import async_get_image
from homeassistant.const import ATTR_ATTRIBUTION, ATTR_UNIT_OF_MEASUREMENT, STATE_UNKNOWN
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import entity_registry as er
from meteofrance_montagne import MeteoFranceMontagneOffSeason
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.meteofrance_montagne.const import DOMAIN
from custom_components.meteofrance_montagne.sensor import (
    GRAIN_OPTIONS,
    SITUATION_OPTIONS,
    TEMPS_OBSERVE_OPTIONS,
    WEATHER_OPTIONS,
)

from .conftest import MASSIF_ID, PNG, load_resource

pytestmark = pytest.mark.usefixtures("mock_call_api")

# Evening of the bulletin day: the next forecast step is 06:00 the next day
BULLETIN_EVENING = "2025-11-21T18:00:00+01:00"


async def setup_entry(hass: HomeAssistant, entry: MockConfigEntry) -> None:
    """Add the entry to Home Assistant and set it up."""
    entry.add_to_hass(hass)
    await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()


def entity_id(hass: HomeAssistant, platform: str, key: str) -> str:
    """Return the entity id of a massif entity."""
    return er.async_get(hass).async_get_entity_id(platform, DOMAIN, f"{MASSIF_ID}_{key}")


def get_state(hass: HomeAssistant, platform: str, key: str):
    """Return the state of a massif entity."""
    return hass.states.get(entity_id(hass, platform, key))


async def test_risque(hass: HomeAssistant, config_entry):
    """Expose the risk level, its zones, slopes and validity."""
    await setup_entry(hass, config_entry)

    state = get_state(hass, "sensor", "risque_max")
    assert state.state == "3"
    assert state.attributes["options"] == ["1", "2", "3", "4", "5"]
    assert state.attributes["entity_picture"].endswith("/RISQUE/3_transparent.png")
    assert state.attributes[ATTR_ATTRIBUTION].startswith("Rédigé par Météo-France")
    assert state.attributes["risque_max_texte"] == "Marqué"
    assert state.attributes["date_validite"] == "2025-11-22T18:00:00"
    assert state.attributes["amendement"] is False
    assert state.attributes["date_diffusion"] == "2025-11-21T16:25:00"
    assert state.attributes["zones"] == [
        {"valeur": "3", "texte": "Marqué", "couleur": "#FF9900"}
    ]
    assert state.attributes["pentes_dangereuses_E"] is True
    assert state.attributes["pentes_dangereuses_N"] is False
    assert state.attributes["resume"] == (
        "Départs spontanés : Nombreux départs pendant les chutes puis au soleil\n"
        "Déclenchements skieurs : Nombreuses plaques friables facilement déclenchables"
    )

    state = get_state(hass, "sensor", "risque_prevision")
    assert state.state == "3"
    assert state.attributes["date_prevision"] == "2025-11-23T00:00:00"


@pytest.mark.parametrize(
    "bulletin_xml",
    [
        load_resource("sample_bulletin.xml").replace(
            b'DATE="2025-11-15T00:00:00" RISQUEMAXI="1"',
            b'DATE="2025-11-15T00:00:00" RISQUEMAXI=""',
        )
    ],
    ids=["day_without_bulletin"],
)
async def test_risque_historique(hass: HomeAssistant, config_entry):
    """Give no risk for the history days without bulletin."""
    await setup_entry(hass, config_entry)

    historique = get_state(hass, "sensor", "risque_max").attributes["historique"]
    assert historique[0] == {"date": "2025-11-15T00:00:00", "risque_max": None}
    assert historique[-1] == {"date": "2025-11-21T00:00:00", "risque_max": "2"}


@pytest.mark.parametrize(
    "bulletin_xml",
    [
        load_resource("sample_bulletin.xml")
        .replace(b'LOC1="" ALTITUDE="" RISQUE2=""', b'LOC1="E" ALTITUDE="" RISQUE2="2"')
        .replace(b'LOC2=""', b'LOC2="O"')
    ],
    ids=["east_west"],
)
async def test_risque_zones_by_orientation(hass: HomeAssistant, config_entry):
    """List both zones of a massif split east/west."""
    await setup_entry(hass, config_entry)

    assert get_state(hass, "sensor", "risque_max").attributes["zones"] == [
        {"valeur": "3", "texte": "Marqué", "couleur": "#FF9900", "localisation": "E"},
        {"valeur": "2", "texte": "Limité", "couleur": "#FFFF00", "localisation": "O"},
    ]


async def test_snow(hass: HomeAssistant, config_entry):
    """Expose the snow lines, the fresh snow and the snowpack."""
    await setup_entry(hass, config_entry)

    state = get_state(hass, "sensor", "enneigement_nord")
    assert state.state == "600"
    assert state.attributes["niveaux"][0] == {"altitude_m": 1500, "enneigement_cm": 25}

    # Always 4 analyses, then 2 forecasts: the 4th entry (2025-11-20) is an analysis
    state = get_state(hass, "sensor", "neige_fraiche")
    assert state.state == "40"
    assert state.attributes[ATTR_UNIT_OF_MEASUREMENT] == "cm"
    assert state.attributes["date_mesure"] == "2025-11-20T00:00:00"
    assert state.attributes["min_cm"] == 20
    # Bulletins before 2026 have no rain
    assert state.attributes["pluie_mm"] is None
    assert [p["date"] for p in state.attributes["previsions"]] == [
        "2025-11-21T00:00:00",
        "2025-11-22T00:00:00",
    ]
    assert set(state.attributes["historique"][0]) == {
        "date",
        "min_cm",
        "max_cm",
        "pluie_mm",
    }

    # The code of the situation, translated by Home Assistant
    state = get_state(hass, "sensor", "stabilite")
    assert state.state == "1"
    assert state.attributes["options"] == ["1", "2", "3", "4", "5", "6"]
    assert state.attributes["titre"] == "Manteau neigeux récent encore instable"
    assert state.attributes["texte"].startswith("Déclenchements provoqués")
    assert state.attributes["situations"] == [
        {"code": "1", "type": "Neige fraîche"},
        {"code": "2", "type": "Neige ventée"},
    ]

    state = get_state(hass, "sensor", "qualite_neige")
    assert state.state == (
        "Le jour se lève samedi avec un beau manteau neigeux tout neuf dès les "
        "fonds de vallée prenant rapidement de l'épaisseur avec l'altitude."
    )
    assert state.attributes["texte_complet"].startswith(state.state)


@pytest.mark.parametrize(
    "bulletin_xml", [load_resource("bulletin_2026.xml")], ids=["bulletin_2026"]
)
async def test_neige_fraiche_bulletin_day(hass: HomeAssistant, config_entry):
    """Count the measure of the bulletin day as an analysis, as since 2026."""
    await setup_entry(hass, config_entry)

    state = get_state(hass, "sensor", "neige_fraiche")
    assert state.attributes["date_mesure"] == "2026-12-01T00:00:00"
    assert [p["date"] for p in state.attributes["previsions"]] == [
        "2026-12-02T00:00:00",
        "2026-12-03T00:00:00",
    ]


@pytest.mark.parametrize(
    "bulletin_xml",
    [
        load_resource("sample_bulletin.xml").replace(
            b'LimiteSud="600" LimiteNord="600"', b'LimiteSud="-1" LimiteNord="2500"'
        )
    ],
    ids=["no_snow_south"],
)
async def test_snow_no_continuous_cover(hass: HomeAssistant, config_entry):
    """Leave unknown the snow line of a slope without continuous snow cover."""
    await setup_entry(hass, config_entry)

    assert get_state(hass, "sensor", "enneigement_nord").state == "2500"
    state = get_state(hass, "sensor", "enneigement_sud")
    assert state.state == STATE_UNKNOWN
    assert state.attributes["limite_sud_m"] is None


@pytest.mark.parametrize(
    "bulletin_xml",
    [
        load_resource("sample_bulletin.xml").replace(
            "Le jour se lève samedi avec".encode(),
            "Limites skiables : non skiable.Le jour se lève samedi avec".encode(),
        )
    ],
    ids=["glued_sentences"],
)
async def test_qualite_glued_sentences(hass: HomeAssistant, config_entry):
    """Stop the state at a period followed by a capital without a space."""
    await setup_entry(hass, config_entry)

    state = get_state(hass, "sensor", "qualite_neige")
    assert state.state == "Limites skiables : non skiable."


LONG_SENTENCE = "Neige sèche et froide sur les pentes nord, " * 10


@pytest.mark.parametrize(
    "bulletin_xml",
    [
        load_resource("sample_bulletin.xml").replace(
            "Le jour se lève samedi".encode(), LONG_SENTENCE.encode()
        )
    ],
    ids=["long_sentence"],
)
async def test_qualite_long_sentence(hass: HomeAssistant, config_entry):
    """Shorten a first sentence too long for a state, keep it whole in the attribute."""
    await setup_entry(hass, config_entry)

    state = get_state(hass, "sensor", "qualite_neige")
    suffix = "… (suite dans l'attribut texte_complet)"
    assert len(state.state) <= 255
    assert state.state.endswith(suffix)
    assert LONG_SENTENCE.startswith(state.state.removesuffix(suffix))
    assert state.attributes["texte_complet"].startswith(LONG_SENTENCE)


async def test_meteo(hass: HomeAssistant, config_entry, freezer):
    """Give the weather of the next forecast step, keep the comment and all the steps."""
    freezer.move_to(BULLETIN_EVENING)
    await setup_entry(hass, config_entry)

    state = get_state(hass, "sensor", "meteo")
    assert state.state == "61"
    assert state.attributes["date_echeance"] == "2025-11-22T06:00:00"
    assert state.attributes["commentaire"] == (
        "Températures très froides le matin malgré le soleil !"
    )
    first, *_, last = state.attributes["echeances"]
    assert first["temps_sensible_texte"] == "Neige faible"
    assert first["mer_nuages"] is None
    assert last["pluie_neige"] is None


@pytest.mark.parametrize(
    ("now", "expected"),
    [
        (
            BULLETIN_EVENING,
            {
                "isotherme_0": "500",
                "limite_pluie_neige": "300",
                "mer_nuages": STATE_UNKNOWN,
                "vent_bas": "45",
                "vent_haut": "85",
                "meteo": "61",
                "date_echeance": "2025-11-22T06:00:00",
            },
        ),
        (
            # Dry weather at 18:00: no rain-snow limit
            "2025-11-22T13:00:00+01:00",
            {
                "isotherme_0": "1200",
                "limite_pluie_neige": STATE_UNKNOWN,
                "mer_nuages": STATE_UNKNOWN,
                "vent_bas": "35",
                "vent_haut": "55",
                "meteo": "0",
                "date_echeance": "2025-11-22T18:00:00",
            },
        ),
        (
            # All the forecast steps are past
            "2025-11-23T01:00:00+01:00",
            {
                "isotherme_0": STATE_UNKNOWN,
                "limite_pluie_neige": STATE_UNKNOWN,
                "mer_nuages": STATE_UNKNOWN,
                "vent_bas": STATE_UNKNOWN,
                "vent_haut": STATE_UNKNOWN,
                "meteo": STATE_UNKNOWN,
                "date_echeance": None,
            },
        ),
    ],
)
async def test_prochaine_echeance(
    hass: HomeAssistant, config_entry, freezer, now, expected
):
    """Give the values of the next forecast step, read in French local time."""
    freezer.move_to(now)
    await setup_entry(hass, config_entry)

    for key in (
        "meteo", "isotherme_0", "limite_pluie_neige", "mer_nuages", "vent_bas", "vent_haut"
    ):
        state = get_state(hass, "sensor", key)
        assert state.state == expected[key], key
        assert state.attributes["date_echeance"] == expected["date_echeance"]

    state = get_state(hass, "sensor", "vent_haut")
    assert state.attributes[ATTR_UNIT_OF_MEASUREMENT] == "km/h"
    assert state.attributes["altitude_m"] == 3000


@pytest.mark.parametrize(
    "bulletin_xml",
    [
        load_resource("sample_bulletin.xml").replace(
            b'ISO0="500" PLUIENEIGE="300" TEMPSSENSIBLE="61" MERNUAGES="-1"',
            b'ISO0="500" PLUIENEIGE="300" TEMPSSENSIBLE="7" MERNUAGES="1400"',
        )
    ],
    ids=["sea_of_clouds"],
)
async def test_mer_nuages(hass: HomeAssistant, config_entry, freezer):
    """Give the top of the sea of clouds of the next forecast step."""
    freezer.move_to(BULLETIN_EVENING)
    await setup_entry(hass, config_entry)

    assert get_state(hass, "sensor", "meteo").state == "7"
    state = get_state(hass, "sensor", "mer_nuages")
    assert state.state == "1400"
    assert state.attributes[ATTR_UNIT_OF_MEASUREMENT] == "m"
    assert state.attributes["date_echeance"] == "2025-11-22T06:00:00"


async def test_avis_off(hass: HomeAssistant, config_entry):
    """Stay off without warning."""
    await setup_entry(hass, config_entry)

    state = get_state(hass, "binary_sensor", "avis_risque_fort")
    assert state.state == "off"
    assert state.attributes["avis"] == ""


@pytest.mark.parametrize(
    "bulletin_xml",
    [
        load_resource("sample_bulletin.xml").replace(
            b"<AVIS/>", b"<AVIS>fort risque d'avalanche</AVIS>"
        )
    ],
    ids=["avis"],
)
async def test_avis_on(hass: HomeAssistant, config_entry):
    """Turn on with a high risk warning."""
    await setup_entry(hass, config_entry)

    state = get_state(hass, "binary_sensor", "avis_risque_fort")
    assert state.state == "on"
    assert state.attributes["avis"] == "fort risque d'avalanche"


async def test_images(hass: HomeAssistant, config_entry, freezer):
    """Serve the downloaded images, dated by the bulletin in UTC."""
    freezer.move_to(BULLETIN_EVENING)
    await setup_entry(hass, config_entry)

    image_id = entity_id(hass, "image", "rose_pentes")
    image = await async_get_image(hass, image_id)
    assert image.content == PNG
    assert image.content_type == "image/png"
    # DATEBULLETIN 16:00 in Paris, winter time
    assert hass.states.get(image_id).state == "2025-11-21T15:00:00+00:00"


async def test_image_not_published(hass: HomeAssistant, config_entry, mock_call_api):
    """Leave unknown an image missing from the API, without hiding the bulletin."""
    side_effect = mock_call_api.side_effect

    async def no_seven_days(url):
        if "/sept-derniers-jours" in url:
            raise MeteoFranceMontagneOffSeason('{"detail":"no matching blob"}')
        return await side_effect(url)

    mock_call_api.side_effect = no_seven_days
    await setup_entry(hass, config_entry)

    assert get_state(hass, "sensor", "risque_max").state == "3"
    assert get_state(hass, "image", "rose_pentes").state != STATE_UNKNOWN
    image_id = entity_id(hass, "image", "sept_derniers_jours")
    assert hass.states.get(image_id).state == STATE_UNKNOWN
    with pytest.raises(HomeAssistantError):
        await async_get_image(hass, image_id)


@pytest.mark.parametrize(
    "bulletin_xml", [load_resource("bulletin_2026.xml")], ids=["bulletin_2026"]
)
async def test_neige_fraiche_pluie(hass: HomeAssistant, config_entry):
    """Expose the rain of the fresh snow measures, None when not given."""
    await setup_entry(hass, config_entry)

    state = get_state(hass, "sensor", "neige_fraiche")
    assert [mesure["pluie_mm"] for mesure in state.attributes["mesures"]] == [
        0,
        0,
        2,
        0,
        None,
        None,
    ]


@pytest.mark.parametrize(
    "bulletin_xml", [load_resource("bulletin_2026.xml")], ids=["bulletin_2026"]
)
async def test_text_line_breaks(hass: HomeAssistant, config_entry):
    """Keep the paragraphs of the texts in the attributes, not in the states."""
    await setup_entry(hass, config_entry)

    state = get_state(hass, "sensor", "stabilite")
    assert (
        "semaine dernière.\n\nDéclenchements provoqués :\nPeu probable : "
        in state.attributes["texte"]
    )

    state = get_state(hass, "sensor", "qualite_neige")
    assert state.state == (
        "Enneigement : Enneigement encore peu épais avec de nombreux cailloux et "
        "sans pentes réellement skiables."
    )
    assert state.attributes["texte_complet"].startswith(
        "Enneigement :\nEnneigement encore peu épais"
    )


@pytest.mark.parametrize(
    "bulletin_xml",
    [
        load_resource("sample_bulletin.xml").replace(
            b'DATE="2025-11-22T06:00:00" FF1="45" DD1="NO" FF2="85" DD2="NO" ISO0="500" PLUIENEIGE="300" TEMPSSENSIBLE="61"',
            b'DATE="2025-11-22T06:00:00" FF1="45" DD1="NO" FF2="85" DD2="NO" ISO0="500" PLUIENEIGE="300" TEMPSSENSIBLE="12"',
        )
    ],
    ids=["unknown_code"],
)
async def test_meteo_unknown_code(hass: HomeAssistant, config_entry, freezer):
    """Leave unknown a weather code missing from the states, keep it in the steps."""
    freezer.move_to(BULLETIN_EVENING)
    await setup_entry(hass, config_entry)

    state = get_state(hass, "sensor", "meteo")
    assert state.state == STATE_UNKNOWN
    assert state.attributes["echeances"][0]["temps_sensible"] == 12


@pytest.mark.parametrize("lang", ["fr", "en"])
@pytest.mark.parametrize(
    ("key", "options"),
    [
        ("stabilite", SITUATION_OPTIONS),
        ("meteo", WEATHER_OPTIONS),
        ("temps_observe", TEMPS_OBSERVE_OPTIONS),
        ("neige_surface", GRAIN_OPTIONS),
    ],
)
def test_enum_translations(lang, key, options):
    """Translate every state of the ENUM sensors."""
    path = (
        Path(__file__).parents[1]
        / "custom_components/meteofrance_montagne/translations"
        / f"{lang}.json"
    )
    states = json.loads(path.read_text())["entity"]["sensor"][key]["state"]
    assert list(states) == options
