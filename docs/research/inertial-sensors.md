# Inertial sensors for foot and leg motion

[Home](../../README.md) · [Research](README.md) · [Historical OpenSki scope](../history/README.md)

> December 2026 feasibility study from the earlier ski-led research. Proposed follow-up in this article is historical. See the [current hardware survey](hardware.md) for the refreshed scope.

An inertial adapter needs to recover samples with their axes, scale, sampling rate and clock semantics. OpenSki also needs a mount that couples repeatably to the foot or shank, survives the intended conditions and can record when the receiver is out of range. The December 4, 2026 investigation compared documented and source-inspected paths and exercised software offline. No devices were paired, flashed or tested.

## Candidates and evaluation plan

| Candidate | Why it was included | What the evaluation did |
| --- | --- | --- |
| **Movesense Flash** | Commercial reference candidate with onboard logging and a documented export route. | Inspected the device library, decoded a vendor SBEM sample and exercised synthetic parsers. |
| **XIAO nRF52840 Sense with N3-style firmware** | Self-build route with documented BLE packets and device timing. | Inspected the board and streaming firmware to identify what a logger would still need. |
| **OpenIMU-MiniLogger** | Existing offline microSD logger design. | Inspected its file format and built the Arduino firmware without flashing a device. |
| **SkiSense and MetaMotion** | Ski-specific design reference and commercial logger alternatives. | Reviewed their documented capabilities, export paths and reuse or access constraints. |

The evaluation compared a commercial reference path with self-build options. Its recommendation for the first bench trial follows the sample results below.

## Reference logger and software evidence

The Movesense Flash path uses the Movesense device library's documented 9-axis measurement resource, device-local block stamps and optional time anchors. The GATT SensorData Protocol has binary transport, separate from the MDS route that presents JSON to the app. Offline logs can be fetched and decoded from SBEM using the vendor tools. The evaluated device-library revision was `release_2.3.1` at `c070ca2`. Exact descriptor requirements can vary across the device family. Onboard circular logging means capacity and overwrite behavior need checking at the intended rate.

| Reported runtime test | Finding |
| --- | --- |
| Synthetic binary decoder and JSON parsing | A generated block round-tripped, and a missing continuation was counted. A separate documented-shape JSON fixture produced 2 rows at 52 Hz. |
| Vendor sample through the SBEM decoder | 1,596 decoded records, comprising 1,594 IMU blocks and two time records. Four samples per block yielded 6,376 samples. |
| Audit sample timing | Observed 79–81 ms block intervals, no detected gap and about 50.03 Hz effective rate by device clock. Two UTC anchors showed about 1.99 ms change in offset over the sample's roughly 127 s IMU timestamp span. |
| Compile OpenIMU-MiniLogger firmware | The Arduino PlatformIO `esp32dev` build produced a firmware image using the pinned `espressif32@3.5.0` platform. The evaluated ESP-IDF build path failed. |

The SBEM result establishes a usable sample-decoding path. Drift observed in the vendor sample is specific to those bytes. Within-block sample times are reconstructed using rate and block semantics, so a four-sample result is not a universal packet layout. Store the original unsigned block timestamp, anchor events and measured cadence and record the interpolation assumption when emitting sample times. Range, calibration and units should come from confirmed metadata.

## Recommended first bench candidate

**Movesense Flash is the provisional first choice for a bench trial.** It had the strongest evidence for an offline import path. The evaluation decoded an official SBEM sample into 6,376 samples and recovered the block timestamps and optional UTC anchors needed for timing analysis. The XIAO/N3 route is the preferred self-build comparison. Its evaluated firmware streams over BLE, so comparable offline capture would require adding and testing a logger.

This is a shortlist decision based on software evidence. Confirm export access and SDK terms, then compare actual devices for mounting, storage, clock drift and recovery after a connection loss before selecting OpenSki hardware.

## Alternative paths

| Candidate | Evidence and consequence |
| --- | --- |
| Movesense Flash | Commercial reference candidate with the most concrete evaluated offline software route. The decoder and device SDK have separate terms. The hardware design was not found in the reviewed sources. Delivery, fit, power and actual usable recording duration remain open. |
| XIAO nRF52840 Sense with N3-style firmware | Six-axis board and a reference BLE design with device ticks and sequence markers. It would need a logger, mounting, power and a known scaling policy. The inspected N3 firmware streams only. |
| OpenIMU-MiniLogger | Offline microSD design with tagged binary files and sparse wall-clock records. Published source and design files lacked an explicit reuse license in the inspected checkout. The build alone establishes toolchain feasibility. |
| SkiSense | Ski-specific design reference with GNSS/IMU and local storage. The inspected source identifies separate code and hardware terms. It is a build path with no unit tested here. |
| MetaMotion variants | Documented accelerometer and logger capabilities were of interest. The evaluation did not establish a reliable procurement route and verified offline decoder for the shortlist. |

Prototype with a documented commercial export if procurement and SDK terms permit. In parallel, use a small self-built IMU to test the adapter interface and decide whether adding offline logging is worthwhile. The adapter should report stable device identity, mount and orientation, nominal and measured rate, timestamp source, range, gap and clipping status. Validate file integrity against counts and hashes before making the sensor log available for review. Keep orientation estimates and derived turn metrics traceable to their raw channels.

Next, test two units with simultaneous start, intermediate and end events, interrupt downloads and verify byte-for-byte recovery, and record saturation, mount repeatability and storage/battery endurance. Characterize safe use and timing under the expected temperatures before any field comparison. Aggregate results here come from sample and synthetic software work. The vendor sample, generated binary and original fixtures are outside this wiki.

[Movesense library revision](https://bitbucket.org/movesense/movesense-device-lib/src/c070ca2b5de9981f042334d6d1dbae7674f36d75/) · [Movesense GATT documentation](https://www.movesense.com/docs/esw/gatt_sensordata_protocol/) · [OpenIMU-MiniLogger revision](https://github.com/introlab/OpenIMU-MiniLogger/tree/436f5e6caf2dea375c815e73e659914844934e61) · [SkiSense revision](https://github.com/pulp-bio/skisense-platform/tree/3e76548d43c5cc6ef663e0a4c4f0feb43d0d59b4)
