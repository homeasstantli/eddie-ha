"""Two buttons: cast Eddie playing, cast Eddie driving to the grocery."""
from __future__ import annotations

from homeassistant.components.button import ButtonEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import async_cast
from .const import DOMAIN, SCENES


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback) -> None:
    async_add_entities(EddieCastButton(hass, entry, scene, name) for scene, name in SCENES.items())


class EddieCastButton(ButtonEntity):
    _attr_has_entity_name = False
    _attr_icon = "mdi:cast"

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry, scene: str, name: str) -> None:
        self.hass = hass
        self._entry = entry
        self._scene = scene
        self._attr_name = name
        self._attr_unique_id = f"{entry.entry_id}_{scene}"

    async def async_press(self) -> None:
        await async_cast(self.hass, self._entry, self._scene)
