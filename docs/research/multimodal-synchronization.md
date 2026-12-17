# Aligning sensor recordings and video

[Home](../../README.md) · [Research](README.md) · [Movement Hub](../concept/architecture.md)

> December 2026 feasibility study from the earlier ski-led research. Proposed follow-up in this article is historical. See the [current synchronization synthesis](synchronization.md) for the refreshed scope.

Can independently recorded streams support a shared review timeline after a skier leaves radio range? Two mappings matter. A connected recorder can compare the clocks of the computers exchanging packets. The adapter still has to relate the sampling clock inside a sensor to the computer sending those packets. Offline loggers and cameras may need shared observable events to estimate that relationship later.

## Tools and evaluation plan

**LSL, LabRecorderCLI, XDF and pyxdf** formed the live capture and readback path. Three generated cases isolated ordinary jitter, clock drift with a dropout, and misleading push-time timestamps from batched data. A separate XDF clock-offset probe tested what the reader could recover when offset observations were available. A generated video tested how presentation timestamps and camera clock assumptions affect alignment.

## A loopback experiment with known event times

The December 4, 2026 evaluation recorded generated streams on Ubuntu 24.04 with Python 3.12.3, liblsl 1.18.0.b10, pylsl 1.19.1, LabRecorderCLI 1.18.2 and pyxdf 1.18.0. It generated two IMU streams, pressure and markers using known pulse times. The analysis located pulse centers from recorded signals, used pressure pulses as the alignment reference and compared event estimates with the fixture's known timeline. The pressure reference itself had +50 ppm injected error in the drift case.

**Reported runtime test.** Cells show median / maximum absolute event errors in milliseconds. There were six to eight expected events per stream. The batched case lacked a second stream for anchor fitting.

| Case and stream | Raw | pyxdf dejitter | Event-anchor fit |
| --- | ---: | ---: | ---: |
| 30 s aligned, 200 Hz IMU with adapter jitter | 0.85 / 1.39 | 0.02 / 0.06 | 0.47 / 2.03 |
| 40 s drift, 100 Hz IMU at −150 ppm | 2.61 / 5.03 | 2.61 / 5.03 | 1.02 / 1.63 |
| 40 s drift, 200 Hz IMU at +300 ppm | 5.92 / 10.11 | 5.92 / 10.11 | 1.12 / 1.69 |
| 15 s, 100 Hz IMU in 20-sample batches stamped at push | 77.9 / 101.9 | 94.8 / 95.9 | Unavailable |

A 3.6 s dropout removed 720 expected samples and one of eight anchors from the drifted 200 Hz stream. The timestamp-gap check flagged it without filling the interval. The aligned case also lost early samples as recorder inlets started up. The alignment fit helped when the error accumulated with time. On mildly jittered aligned streams, the extra fit introduced error relative to dejitter alone.

In a separate synthetic test with 6,000 samples and 12 XDF clock observations, pyxdf recovered roughly 249.93 ms and 60.6 ppm from an injected 250 ms and 60 ppm. The maximum absolute residual was 0.073 ms, down from 253.6 ms. These clean offset observations were generated. In real loopback capture the host correction shortcut returned zero, so the trial leaves network asymmetry and device timing unmeasured.

## Preserve timing before processing

**Source inspection.** LSL stamps represent the sending host's monotonic clock domain when the adapter supplies suitable values. Inlet probes can estimate host-clock offsets while hosts are connected. They cannot reconstruct sample times discarded by a BLE adapter. XDF carries per-sample timestamps, stream descriptors and clock-offset observations. Store arrival times, device ticks and identified gaps explicitly in separate fields or metadata. Keep raw and corrected reader views distinct. The [format experiment](data-formats-and-commons.md) shows that reader defaults can rewrite timing across a short dropout.

A 40 s generated 30 fps video with a 0.400 s container offset had a first frame presentation timestamp of 6144 at a time base of 1/15360 s. Replacing PTS with frame index divided by nominal FPS loses that offset. A simulated +250 ppm camera clock error with a single offset anchor left 8.4 ms maximum residual. Two anchors fit the exactly linear fixture. A real shutter's acquisition instant still needs observable evidence.

## Prototype choice and next checks

Use LSL/LabRecorder as a connected capture candidate. Keep offline native files and derive a Hub timeline from device metadata and shared events at import. Store each video PTS and time base, keep original media, and record the fit method, anchors, residuals and uncertainty. A failed alignment should still leave a reviewable session with the affected interval marked as uncertain.

Compare two independent loggers and one phone in a bench session with shared events near the beginning, middle and end. Hold some events out of the fit, assess longer takes, repeat with deliberate connection loss and verify gaps. Report per-modality error and missingness before defining acceptable thresholds for an exercise. The archived fixtures and residuals underlie these results. The wiki includes the method and aggregates, with hardware tests still pending.

[liblsl at the evaluated revision](https://github.com/sccn/liblsl/tree/a5a8101c77947da645b5dca01e972f1a0a4928db) · [LabRecorder 1.18.2](https://github.com/labstreaminglayer/App-LabRecorder/releases/tag/v1.18.2) · [pyxdf 1.18.0](https://pypi.org/project/pyxdf/1.18.0/) · [XDF specification](https://github.com/sccn/xdf/wiki/Specifications)
