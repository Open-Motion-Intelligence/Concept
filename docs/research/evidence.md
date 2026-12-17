# Evidence register

[Research index](README.md)

This register records selected findings reported in the preparatory research handoffs, consolidated on December 17, 2026. Original reports were AI-assisted working material; the findings below have been checked against the supplied report text, not independently reproduced here. Public source links point to relevant upstream projects, not proof of our own historical execution. Raw working archives are not published as part of this draft. A maintainer can add reviewed, reproducible supporting artifacts over time.

| ID | Historical study / evidence type | Reported observation | Boundary |
| --- | --- | --- | --- |
| E01 | Open IMU, Dec 4; upstream sample and build | Movesense SBEM sample decoded, 1,596 records; OpenIMU Arduino firmware build | No flashing or device accuracy |
| E02 | Pressure sensing, Dec 4; fixture tests | OpenGo text export 1,695 × 53, 100 Hz; synthetic ORPHE packet decoded | No calibrated insole test; native file format unsupported by reviewed library |
| E03 | Multimodal sync, Dec 4; synthetic loopback | Drift case median event error 5.9 → 1.1 ms after correction | Not hardware timing accuracy |
| E04 | Integration architecture, Dec 4; source/runtime | Open Wearables checkout 4fda287, four-container synthetic ingest/read | No manufacturer OAuth or device pairing |
| E05 | Sovereign infrastructure, Dec 11; runtime | Endurain 0.21.2 and CSS 7.3.1, 110 checks; original-file transfer and scoped revocation; restore resurrected grant | Same host/admin, no independent governance |
| E06 | Analysis ecosystem, Dec 11; runtime | GoldenCheetah 3.8 and OpenFlight 0.2.0; 21/21 stages, 33 tests passed, 29/29 negative controls | Synthetic inputs, no trained model or hardened sandbox |
| E07 | Cycling runtime, Dec 11; synthetic | Endurain/GC FIT comparison, 10/10 byte-exact originals, speed discrepancy | No real ride or BLE sensor |
| E08 | Final architecture review, Dec 11; desk checks | Product-specific phone upload paths; missing guaranteed shared golf event anchor | No new runtime tests; historical no-platform recommendation superseded |

## Upstream references

- [Movesense API](https://www.movesense.com/docs/esw/api_reference/), [Bangle.js](https://www.espruino.com/Bangle.js2)
- [Open Wearables](https://github.com/the-momentum/open-wearables), [Home Assistant](https://github.com/home-assistant/core)
- [Endurain](https://github.com/endurain-project/endurain), [Community Solid Server](https://github.com/CommunitySolidServer/CommunitySolidServer)
- [GoldenCheetah 3.8](https://github.com/GoldenCheetah/GoldenCheetah/releases/tag/v3.8), [OpenFlight](https://github.com/open-flight/openflight)
- [LSL](https://labstreaminglayer.readthedocs.io/), [pyxdf](https://github.com/xdf-modules/pyxdf)

## Newly authored example

The [synthetic session demo](../../examples/session-demo/README.md) is separate from E01–E08. Its generated fixtures, tests and [reproduction results](../../examples/session-demo/TEST_RESULTS.md) are included. The example verifies a fixture-level data association and export. Deployment and hardware acquisition remain planned work. Current device availability and behavior must be checked separately from these historical studies.
