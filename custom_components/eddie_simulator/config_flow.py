"""Set up Eddie Simulator from the UI."""
from __future__ import annotations

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.helpers import selector

from .const import CONF_PLAYER, CONF_URL, DEFAULT_URL, DOMAIN


class EddieConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")
        if user_input is not None:
            return self.async_create_entry(title="Eddie Simulator", data=user_input)
        schema = vol.Schema(
            {
                vol.Required(CONF_PLAYER): selector.EntitySelector(
                    selector.EntitySelectorConfig(domain="media_player", integration="cast")
                ),
                vol.Required(CONF_URL, default=DEFAULT_URL): str,
            }
        )
        return self.async_show_form(step_id="user", data_schema=schema)
