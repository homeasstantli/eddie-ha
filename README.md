# Eddie Simulator for Home Assistant

Two buttons that cast scenes of the Eddie Simulator game to a Chromecast or Google TV:

- **Cast Eddie playing** shows Eddie and friends on the playground.
- **Cast Eddie driving to the grocery** shows the grocery run.

Both open the game's full-screen cast mode (`?scene=play` / `?scene=drive`) on the cast device using DashCast.

## Install with HACS
1. HACS, three-dot menu, **Custom repositories**: add this repository as type **Integration**.
2. Install **Eddie Simulator**, then restart Home Assistant.
3. **Settings, Devices & services, Add integration, Eddie Simulator.** Pick your cast device. The game address defaults to the public page.

## Use
Press either button, or call the service `eddie_simulator.cast_scene` with `scene: play` or `scene: drive` (optional `entity_id` to pick another cast device).

Needs the Home Assistant Cast integration and a device that supports DashCast (Chromecast, Google TV, Nest Hub).
