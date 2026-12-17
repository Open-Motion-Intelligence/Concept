# Mobile acquisition and independently chosen destinations

[Research index](README.md)

A usable sensor integration cannot assume the phone is always online, the user runs a public server, or a manufacturer permits raw-data export. Three paths should coexist: existing provider integrations, direct capture using a documented SDK/protocol, and file-based import. The initial workflow can use a simple reliable path rather than build a universal smartphone application.

## Existing recorder paths

The December 11 desk check reviewed released recorder versions. RunnerUp 2.11.0.1 supports authenticated GPX upload to Endurain; Gadgetbridge 0.92.0 supports FIT delivery with its Internet Helper add-on. Both routes were documented or source-inspected for Endurain, not tested with physical devices or a generic OMI endpoint. OpenTracks 4.29.0 supports export to a folder, with no Internet permission in the inspected manifest. FitoTrack 16.3 has generic HTTP POST export, but the reviewed release did not include a bearer-token header. Later source changes are not evidence of shipped functionality. These findings are dated and not an exhaustive survey.

## Direct hardware path

For independently developed sensors, expose a documented file/upload contract and reference adapter. A mobile or local gateway can translate device-native packets into a preserved original plus metadata. It must handle interruption, clock reset, duplicates and retry, and avoid using receipt time as a surrogate for capture time. On-device buffering is device-specific. Support for arbitrary BLE sensor streams must be tested separately from an existing activity recorder's heart-rate or cadence support.

## Operator reachability and rights

A managed pilot offers an authenticated HTTPS destination without requiring users to configure servers. An organization can operate its own reachable service; a home instance may need LAN delivery, VPN or another explicit solution. No compulsory OMI relay is planned. The user chooses each destination and its permissions. Vendor APIs and exports require checking supported data, access terms and downstream usage rights before integration; approval-dependent cloud APIs should not be the only reference path.

Candidates and sources: [Open Wearables](https://github.com/the-momentum/open-wearables), [RADAR-base](https://github.com/RADAR-base), [Gadgetbridge](https://codeberg.org/Freeyourgadget/Gadgetbridge), [OpenTracks](https://github.com/OpenTracksApp/OpenTracks), [RunnerUp](https://github.com/jonasoreland/runnerup), [FitoTrack](https://codeberg.org/jannis/FitoTrack). See [evidence register](evidence.md) for historical scope. The generic automatic mobile upload problem remains open.
