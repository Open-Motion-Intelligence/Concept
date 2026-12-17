# Foot pressure without a custom hardware dependency

[Home](../../README.md) · [Research](README.md) · [Historical OpenSki scope](../history/README.md)

> December 2026 feasibility study from the earlier ski-led research. Proposed follow-up in this article is historical. See the [current hardware survey](hardware.md) for the refreshed scope.

Foot loading can add context to the movement visible in video and motion measured by an IMU. The useful quantity depends on the instrument. A scaled pressure channel, a force zone, an ADC count and a calculated center of pressure need different interpretations. The December 4, 2026 evaluation inspected commercial and open designs and ran two import probes using Python 3.14.7 and Node 26.7.0. Hardware, boot fit, calibration and accuracy were outside the tests.

## Insoles selected for the import probes

| Candidate | Why it was selected | What the evaluation ran |
| --- | --- | --- |
| **Moticon OpenGo** | Commercial reference candidate with an offline export path for scaled pressure measurements. | Parsed a vendor-supplied OpenGo text export using the upstream Python library. |
| **ORPHE INSOLE β** | Alternative with a documented BLE packet format that exposes raw pressure-sensor counts. | Decoded a synthetic packet using the upstream JavaScript SDK. |

These selections were for software feasibility. Hardware selection for OpenSki remains open and depends on export access, boot fit, calibration and timing. The other candidates below were assessed through documentation or source inspection.

## Import probe results

**Reported runtime test.** The Apache-2.0 `moticon-opengo` v1.0.3 parser loaded a vendor text export with 1,695 rows and 53 columns at 100 Hz, with 16 pressure channels per side. The three upstream tests passed. The fixture audit counted 3,362 missing cells, all in auxiliary step columns. The text export carried pressure in N/cm², per-side channel groups, relative sample time and an absolute start field. Acceleration, angular rate and derived total force and center of pressure occupy distinct groups. The inspected library also reads gait workbooks. A native OpenGo container reader was not found. The text values are scaled and the parser exposes neither raw voltage nor calibration coefficients. A file can be parsed offline once exported. The evaluated January 2026 price list described raw export through a paid Base Module. Procurement, export entitlement and delivery require separate confirmation.

**Reported runtime test.** The pinned ORPHE INSOLE.js SDK decoded a generated 104-byte packet with two samples of six unsigned pressure counts and the experimental manifest passed validation. No ORPHE device produced those bytes. **Source inspection** found device time-of-day, packet-level timing shared among contained samples and a separate host receipt timestamp. Date assembly in the parser depends on the host. Side comes from device information. The adapter must keep counts separate from calibrated output and record whether a conversion used supplied or default coefficients. The SDK's usage policy is source-available with restrictions. The original access survey reported a restricted evaluation-kit route without stock established for this project.

## Other candidates and the fallback

| Path | What it offers | Remaining dependency |
| --- | --- | --- |
| novel loadsol | Documented small numbers of force zones | Force-zone readings have different semantics than a pressure map. The survey did not verify an offline raw path. |
| XSENSOR, Tekscan F-Scan GO, medilogic | Documented instrument options for higher density | Procurement and export rights/interface need confirmation. |
| smartinsole | Fabrication files and a high-density flexible design | Assembly, calibration and hardware rights need review. |
| Step-Scope and a simple FSR bench design | An accessible experiment with a few zones and relative values | FSR nonlinearity, hysteresis, temperature and unit-to-unit variation. |
| OpenInsole | Research design aimed at force and shear estimation | Hardware and firmware availability was unconfirmed in the reviewed source. |

Keep a neutral pressure adapter optional. Model side, zone geometry, physical quantity and unit, ADC or calibrated status, calibration revision and timing confidence. Preserve vendor-derived force and center of pressure separately. Do not silently assume that a missing side has no load or that matching columns imply comparable calibration. OpenSole is a working-name option for a future reference design.

Use a vendor reference path only if its export and boot fit pass review. Before skiing, compare known loads and repeated cycles, evaluate drift after insertion and temperature change, test left/right identity and missing packets, and check shared event timing with a video and IMU. Report repeatability and failed channels. The base demonstration remains IMU plus video. The vendor export, SDK probe input and logs are outside this wiki.

[Moticon parser at evaluated revision](https://github.com/moticon-rego/moticon-opengo/tree/086e04585f59caa4a12e1f7959a5a8a1a09c6f30) · [Moticon OpenGo product documentation](https://moticon.com/opengo/sensor-insoles) · [Moticon January 2026 price list](https://moticon.com/wp-content/uploads/2021/09/OpenGo-Pricelist-EUR-A4-EN-03.09.pdf) · [ORPHE SDK at evaluated revision](https://github.com/Orphe-OSS/ORPHE-INSOLE.js/tree/78c80d89225b866350f7e057c7bc25fe180a052a) · [OpenInsole research](https://openinsole-gepetto.github.io/) · [FSR limitations](https://pmc.ncbi.nlm.nih.gov/articles/PMC5903557/)
