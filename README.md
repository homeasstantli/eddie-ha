# Eddie Simulator for Home Assistant

Two buttons that cast scenes of the Eddie Simulator game to a Chromecast or Google TV:

- **Cast Eddie playing** shows Eddie and friends on the playground.
- **Cast Eddie driving to the grocery** shows the grocery run.

Each button plays a short video clip (`assets/cast/play.mp4`, `assets/cast/drive.mp4` on the game's page) on the cast device with a normal `media_player.play_media` call.

## Install with HACS
1. HACS, three-dot menu, **Custom repositories**: add this repository as type **Integration**.
2. Install **Eddie Simulator**, then restart Home Assistant.
3. **Settings, Devices & services, Add integration, Eddie Simulator.** Pick your cast device. The game address defaults to the public page.

## Use
Press either button, or call the service `eddie_simulator.cast_scene` with `scene: play` or `scene: drive` (optional `entity_id` to pick another cast device).

Needs the Home Assistant Cast integration and a Chromecast or Google TV. The clips must exist on the game's page.
