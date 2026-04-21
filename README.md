# Jellyfin Browser

Home Assistant custom integration for browsing Jellyfin content, Live TV, and cast-capable Jellyfin clients.

## Features
- Config flow for Jellyfin server URL and API key
- Library summary sensor and cast-device summary sensor
- Live TV summary sensor plus Live TV channel and program services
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

## Notes
- Remote playback depends on Jellyfin clients that report `SupportsRemoteControl`.
- Live TV browsing uses Jellyfin's Live TV channels and guide endpoints.

## Support
Open an issue or discussion in this repository.
