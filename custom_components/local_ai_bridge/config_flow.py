"""Config flow for Local AI Bridge."""

from __future__ import annotations

import voluptuous as vol

from homeassistant import config_entries

from .const import (
    CONF_BACKEND_URL,
    DEFAULT_BACKEND_URL,
    DOMAIN,
)


class LocalAIBridgeConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Local AI Bridge."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        """Handle the initial step."""

        if user_input is not None:
            return self.async_create_entry(
                title="Local AI Bridge",
                data=user_input,
            )

        schema = vol.Schema(
            {
                vol.Required(
                    CONF_BACKEND_URL,
                    default=DEFAULT_BACKEND_URL,
                ): str,
            }
        )

        return self.async_show_form(
            step_id="user",
            data_schema=schema,
        )