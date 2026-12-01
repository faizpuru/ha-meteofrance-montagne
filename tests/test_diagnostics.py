"""Tests for the diagnostics platform."""
import pytest
from homeassistant.components.diagnostics import REDACTED
from homeassistant.core import HomeAssistant
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.meteofrance_montagne.diagnostics import (
    async_get_config_entry_diagnostics,
)

pytestmark = pytest.mark.usefixtures("mock_call_api")


async def test_diagnostics(hass: HomeAssistant, config_entry: MockConfigEntry) -> None:
    """Redact the token and expose the bulletin summary."""
    config_entry.add_to_hass(hass)
    await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()

    diag = await async_get_config_entry_diagnostics(hass, config_entry)

    assert diag["entry"]["token"] == REDACTED
    massif = diag["massifs"]["Ariege - Orlu St-Barthelemy"]
    assert massif["bulletin"]["id"] == "72"
    assert massif["bulletin"]["risque_max"] == "3"
    assert massif["bulletin"]["date_bulletin"] == "2025-11-21T16:00:00"
