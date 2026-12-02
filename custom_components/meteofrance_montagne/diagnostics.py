"""Diagnostics for the Météo-France Montagne integration."""
from __future__ import annotations

from typing import Any

from homeassistant.components.diagnostics import async_redact_data
from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from . import MeteoFranceMontagneConfigEntry
from .const import CONF_STATIONS, CONF_TOKEN

TO_REDACT = {CONF_TOKEN}


def _update(coordinator: DataUpdateCoordinator[Any]) -> dict[str, Any]:
    """Return the outcome of the last update of a coordinator."""
    error = coordinator.last_exception
    return {
        "last_update_success": coordinator.last_update_success,
        "last_exception": repr(error) if error else None,
        "update_interval": str(coordinator.update_interval),
    }


async def async_get_config_entry_diagnostics(
    hass: HomeAssistant, entry: MeteoFranceMontagneConfigEntry
) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    data = entry.runtime_data

    massifs: dict[str, Any] = {}
    for subentry_id, coordinator in data.massifs.items():
        subentry = entry.subentries[subentry_id]
        massif: dict[str, Any] = {
            "title": subentry.title,
            "data": dict(subentry.data),
            **_update(coordinator),
        }
        if coordinator.data is not None:
            bulletin = coordinator.data.bulletin
            if bulletin is None:
                massif["hors_saison"] = coordinator.data.message
            else:
                massif["bulletin"] = {
                    "id": bulletin.id,
                    "date_bulletin": bulletin.date_bulletin,
                    "date_diffusion": bulletin.date_diffusion,
                    "date_validite": bulletin.date_validite,
                    "risque_max": bulletin.risque.risque_max,
                }
                # Whether each image was published, without its content
                massif["images"] = {
                    name: content is not None
                    for name, content in coordinator.data.images.items()
                }
        massifs[subentry_id] = massif

    observations: dict[str, Any] | None = None
    if data.observations is not None:
        last = data.observations.data or {}
        observations = {
            **_update(data.observations),
            # Date of the last observation of each checked station
            "stations": {
                station_id: last[station_id].date if station_id in last else None
                for subentry in entry.subentries.values()
                for station_id in subentry.data.get(CONF_STATIONS, {})
            },
        }

    return {
        "entry": async_redact_data(dict(entry.data), TO_REDACT),
        "massifs": massifs,
        "observations": observations,
    }
