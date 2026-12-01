"""Diagnostics for the Météo-France Montagne integration."""
from __future__ import annotations

from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.core import HomeAssistant

from . import MeteoFranceMontagneConfigEntry
from .const import CONF_TOKEN

_TO_REDACT = {CONF_TOKEN}


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: MeteoFranceMontagneConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    massifs: dict[str, Any] = {}
    for subentry_id, coordinator in entry.runtime_data.massifs.items():
        subentry = entry.subentries[subentry_id]
        info: dict[str, Any] = {
            "last_update": (
                coordinator.updated_at.isoformat() if coordinator.updated_at else None
            ),
        }
        if coordinator.data is not None:
            if coordinator.data.bulletin is not None:
                bulletin = coordinator.data.bulletin
                info["bulletin"] = {
                    "id": bulletin.id,
                    "date_bulletin": bulletin.date_bulletin,
                    "risque_max": bulletin.risque.risque_max,
                }
            else:
                info["hors_saison"] = True
                info["message"] = coordinator.data.message
        massifs[subentry.title] = info

    return {
        "entry": async_redact_data(dict(entry.data), _TO_REDACT),
        "massifs": massifs,
    }
