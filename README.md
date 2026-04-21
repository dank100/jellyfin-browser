# Jellyfin Browser

Home Assistant custom integration for browsing Jellyfin content, Live TV, and cast-capable Jellyfin clients.

## Features
- Config flow for Jellyfin server URL and API key
- Library summary sensor and cast-device summary sensor
- Live TV summary sensor plus Live TV channel and program services
- A Home Assistant `select` entity containing all Live TV channels
- Services to list content and active cast-capable devices
- `media_player` entities for remote-controllable Jellyfin sessions

## HACS Installation
1. Open HACS in Home Assistant.
2. Add this repository as a **Custom Repository** with type **Integration**.
3. Install **Jellyfin Browser**.
4. Restart Home Assistant.
5. Add the integration from **Settings -> Devices & services**.

## Configuration
The setup wizard asks for:
- Jellyfin server URL
- Jellyfin API key
- Refresh interval

## Example services
- `jellyfin_browser.get_content`
- `jellyfin_browser.get_devices`
- `jellyfin_browser.get_live_tv_channels`
- `jellyfin_browser.get_live_tv_programs`
- `jellyfin_browser.play_on_device`
- `jellyfin_browser.play_on_home_assistant_device`
- `jellyfin_browser.play_selected_channel_on_home_assistant_device`

## Google Cast
For Chromecast and other Home Assistant `media_player` targets, use `jellyfin_browser.play_on_home_assistant_device`.

Example:

```yaml
action: jellyfin_browser.play_on_home_assistant_device
target:
  entity_id: media_player.living_room_tv
data:
  item_id: "YOUR_JELLYFIN_ITEM_OR_CHANNEL_ID"
```

## Dashboard Idea
One simple Lovelace approach is:
- an `entities` card showing your Google Cast `media_player.*` entities
- the `select.*channel_picker` entity from this integration
- a button that calls `jellyfin_browser.play_selected_channel_on_home_assistant_device`

This integration does not yet ship a custom browse card, but the channel picker plus direct-play services are designed so you can build a dashboard around normal Home Assistant entities, buttons, scripts, and helpers.

A ready-to-edit Lovelace example is included at [examples/lovelace_cast_example.yaml](/Users/dkr/RiderProjects/direct-puma-cache-api/jellyfin-browser/examples/lovelace_cast_example.yaml).

## Notes
- Remote playback depends on Jellyfin clients that report `SupportsRemoteControl`.
- Live TV browsing uses Jellyfin's Live TV channels and guide endpoints.

## Support
Open an issue or discussion in this repository.
