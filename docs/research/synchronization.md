# Synchronization and offline acquisition

[Research index](README.md)

Independent sensors may have different clocks, rates and acquisition delays. The Hub needs to preserve native times, distinguish measurement from arrival time, and record how one clock is mapped to another. Without shared triggers or meaningful anchors, it should not infer precise relationships from row order alone.

## What prior experiments showed

A December 4 synthetic LSL/XDF experiment used liblsl 1.18.0.b10, LabRecorderCLI 1.18.2 and pyxdf 1.18.0 on loopback. Three generated sessions exercised aligned streams, independent clock drift with dropout, and misleading batch push-time stamping. The report records a reduction from 5.9 ms to 1.1 ms median absolute event error in the synthetic 300 ppm drift case after affine correction. Ground truth was separate from the estimator; the reference stream itself had drift. This is a controlled software result, not a validated hardware synchronization accuracy.

LSL is useful for live streams and host-clock offsets. It cannot recover device-internal time that the adapter discards or backfill samples that were never recorded. XDF can preserve recorded stream data; application-level gap and quality metadata still matter. The experiment exposed how stamping a whole batch at arrival can destroy the timing needed for analysis.

## Proposed data quality model

- Keep native timestamps and sequence numbers, with clock ID and reset/rollover information.
- Map to a reference clock using explicit anchors, offset and rate estimate; report residuals and uncertainty.
- Mark gap, interpolation and estimated sample timestamps explicitly. Never silently present inferred data as measurements.
- Preserve original media timebases; frame rate is not a guarantee of evenly spaced timestamps.
- Use coarse event association for session review when sufficient; do not promise impact-time biomechanical precision from a coarse export.

The [standalone example](../../examples/session-demo/README.md) illustrates an affine mapping and event association with generated anchors. It intentionally refuses insufficient anchors, extrapolation and ambiguous matches. It does not use LSL or repeat the reported experiment.

Sources: [Lab Streaming Layer](https://labstreaminglayer.readthedocs.io/), [pyxdf](https://github.com/xdf-modules/pyxdf), [LabRecorder](https://github.com/labstreaminglayer/App-LabRecorder). See [evidence register](evidence.md).
