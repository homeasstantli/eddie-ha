"""Eddie Simulator: cast two scenes of the game to a Chromecast / Google TV."""
from __future__ import annotations

import json
from urllib.parse import urlencode

import voluptuous as vol

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.helpers import config_validation as cv

from .const import CONF_PLAYER, CONF_URL, DOMAIN, SCENES

PLATFORMS = ["button"]
SERVICE_CAST = "cast_scene"

CAST_SCHEMA = vol.Schema(
    {
        vol.Required("scene"): vol.In(list(SCENES)),
        vol.Optional("entity_id"): cv.entity_id,
    }
)


def scene_url(base: str, scene: str) -> str:
    """The game page for a scene, in full-screen cast mode."""
    return f"{base.rstrip('/')}/?{urlencode({'scene': scene})}"


async def async_cast(hass: HomeAssistant, entry: ConfigEntry, scene: str, player: str | None = None) -> None:
    """Show the scene on the cast device with DashCast."""
    player = player or entry.data[CONF_PLAYER]
    url = scene_url(entry.data[CONF_URL], scene)
    await hass.services.async_call(
        "media_player",
        "play_media",
        {
            "entity_id": player,
            "media_content_type": "cast",
            "media_content_id": json.dumps({"app_name": "dashcast", "media_id": url, "force": True}),
        },
        blocking=True,
    )


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = entry

    async def handle_cast(call: ServiceCall) -> None:
        await async_cast(hass, entry, call.data["scene"], call.data.get("entity_id"))

    if not hass.services.has_service(DOMAIN, SERVICE_CAST):
        hass.services.async_register(DOMAIN, SERVICE_CAST, handle_cast, schema=CAST_SCHEMA)
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if ok:
        hass.data[DOMAIN].pop(entry.entry_id, None)
        if not hass.data[DOMAIN]:
            hass.services.async_remove(DOMAIN, SERVICE_CAST)
    return ok
