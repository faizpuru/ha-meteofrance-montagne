"""Tests for the diagnostics platform."""
import pytest
from homeassistant.components.diagnostics import REDACTED
from homeassistant.core import HomeAssistant
from meteofrance_montagne import MeteoFranceMontagneApiError
from pytest_homeassistant_custom_component.common import MockConfigEntry
from pytest_homeassistant_custom_component.components.diagnostics import (
    get_diagnostics_for_config_entry,
)

from .conftest import STATION_ID

pytestmark = pytest.mark.usefixtures("mock_call_api")


async def setup_entry(hass: HomeAssistant, entry: MockConfigEntry) -> None:
    """Add the entry to Home Assistant and set it up."""
    entry.add_to_hass(hass)
    await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()


async def test_diagnostics(hass: HomeAssistant, hass_client, config_entry) -> None:
    """Redact the key and sum up the bulletin and the updates of each massif."""
    await setup_entry(hass, config_entry)

    diag = await get_diagnostics_for_config_entry(hass, hass_client, config_entry)

    assert diag["entry"] == {"token": REDACTED}
    (subentry_id,) = config_entry.subentries
    massif = diag["massifs"][subentry_id]
    assert massif["title"] == "Ariege - Orlu St-Barthelemy"
    assert massif["data"]["massif"] == 72
    assert massif["last_update_success"] is True
    assert massif["last_exception"] is None
    assert massif["bulletin"] == {
        "id": "72",
        "date_bulletin": "2025-11-21T16:00:00",
        "date_diffusion": "2025-11-21T16:25:00",
        "date_validite": "2025-11-22T18:00:00",
        "risque_max": "3",
    }
    assert all(massif["images"].values())
    assert diag["observations"] is None


async def test_diagnostics_failed_update(
    hass: HomeAssistant, hass_client, config_entry, mock_call_api
) -> None:
    """Give the error of the last update."""
    await setup_entry(hass, config_entry)
    (coordinator,) = config_entry.runtime_data.massifs.values()
    mock_call_api.side_effect = MeteoFranceMontagneApiError("HTTP 500")
    await coordinator.async_refresh()

    diag = await get_diagnostics_for_config_entry(hass, hass_client, config_entry)

    (subentry_id,) = config_entry.subentries
    massif = diag["massifs"][subentry_id]
    assert massif["last_update_success"] is False
    assert "HTTP 500" in massif["last_exception"]


@pytest.mark.usefixtures("mock_nivo")
async def test_diagnostics_stations(
    hass: HomeAssistant, hass_client, station_entry
) -> None:
    """Give the date of the last observation of each checked station."""
    await setup_entry(hass, station_entry)

    diag = await get_diagnostics_for_config_entry(hass, hass_client, station_entry)

    assert diag["observations"]["last_update_success"] is True
    assert diag["observations"]["stations"] == {STATION_ID: "2026-02-12T12:02:00Z"}
