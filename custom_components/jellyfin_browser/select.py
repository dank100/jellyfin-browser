"""Select entities for Jellyfin Browser."""

from __future__ import annotations

from typing import Any

from homeassistant.components.select import SelectEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.restore_state import RestoreEntity
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import JellyfinBrowserCoordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Jellyfin Browser select entities."""
    coordinator: JellyfinBrowserCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([JellyfinChannelSelect(coordinator, entry)])


class JellyfinChannelSelect(CoordinatorEntity[JellyfinBrowserCoordinator], RestoreEntity, SelectEntity):
    """Select entity containing all Live TV channels."""

    _attr_has_entity_name = True
    _attr_name = "Channel Picker"
    _attr_icon = "mdi:format-list-bulleted"

    def __init__(self, coordinator: JellyfinBrowserCoordinator, entry: ConfigEntry) -> None:
        super().__init__(coordinator)
        self._entry = entry
        self._attr_unique_id = f"{entry.entry_id}_channel_picker"
        self._current_option: str | None = None

    async def async_added_to_hass(self) -> None:
        """Restore the last selected channel when possible."""
        await super().async_added_to_hass()
        last_state = await self.async_get_last_state()
        if last_state and last_state.state in self.options:
            self._current_option = last_state.state
        elif self.options:
            self._current_option = self.options[0]

    @property
    def options(self) -> list[str]:
        """Return all available channel labels."""
        return [
            _channel_option(channel)
            for channel in self.coordinator.data.get("live_tv_channels", [])
        ]

    @property
    def current_option(self) -> str | None:
        """Return the currently selected channel."""
        if self._current_option in self.options:
            return self._current_option
        if self.options:
            return self.options[0]
        return None

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        """Expose channel metadata for dashboards and templates."""
        channels = self.coordinator.data.get("live_tv_channels", [])
        selected_id = self.selected_channel_id
        return {
            "selected_channel_id": selected_id,
            "channels": [
                {
                    "label": _channel_option(channel),
                    "id": channel.get("Id"),
                    "name": channel.get("Name"),
                    "number": channel.get("ChannelNumber"),
                    "current_program": (channel.get("CurrentProgram") or {}).get("Name"),
                }
                for channel in channels
            ],
        }

    @property
    def selected_channel_id(self) -> str | None:
        """Return the selected channel id."""
        current = self.current_option
        if not current:
            return None
        for channel in self.coordinator.data.get("live_tv_channels", []):
            if _channel_option(channel) == current:
                return channel.get("Id")
        return None

    async def async_select_option(self, option: str) -> None:
        """Select a Jellyfin channel."""
        if option not in self.options:
            raise ValueError(f"Unknown channel option: {option}")
        self._current_option = option
        self.async_write_ha_state()

    @property
    def device_info(self) -> dict[str, Any]:
        """Return device info for the integration."""
        return {
            "identifiers": {(DOMAIN, self._entry.entry_id)},
            "name": self.coordinator.data["server_name"],
            "manufacturer": "Jellyfin",
            "model": "Server",
            "sw_version": self.coordinator.data.get("version"),
        }


def _channel_option(channel: dict[str, Any]) -> str:
    """Build a friendly channel label."""
    number = channel.get("ChannelNumber")
    name = channel.get("Name") or "Unknown Channel"
    if number:
        return f"{number} - {name}"
    return name
