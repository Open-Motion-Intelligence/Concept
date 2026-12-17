# Technical research and experimental evidence

[Home](../../README.md) · [Current architecture](../concept/architecture.md)

These articles synthesize preparatory AI-assisted investigations from December 2026. They are organized by technical question rather than by historical assignment. Reported runtime results are drawn from archived reports and logs, not independently repeated during this editorial consolidation. Where evidence is source inspection only, it is identified. Hardware was not physically tested in the cited investigations. No real participant recordings are published here.

| Article | Key question |
| --- | --- |
| [Existing ecosystems and integration](ecosystems.md) | Where is reuse possible and what remains missing? |
| [Open and accessible sensor hardware](hardware.md) | Can independent developers provide usable raw measurements? |
| [Synchronization and data quality](synchronization.md) | How can separate clocks be associated without inventing precision? |
| [Mobile acquisition and gateway](acquisition.md) | How can data reach a chosen operator without a new universal app? |
| [Independent operation and stewardship](infrastructure.md) | What do existing stacks already achieve, and where do they fail? |
| [Reusable analyses and AI](analysis.md) | How can outputs remain attributable and useful across tools? |
| [Reference workflows](demonstrators.md) | What did prior cycling tests establish and what is needed for golf? |
| [Evidence register](evidence.md) | Versions, results, limitations and source pointers |

Evidence terminology: **reported runtime** means a previous archived experiment ran against specified software or fixtures; **source review** means code or documentation was examined; **proposal** means a design direction not yet implemented. Current availability, pricing, licenses and behavior may differ from the historical versions. The [example](../../examples/session-demo/README.md) is a newly authored standalone synthetic exercise and has its own local tests; it does not rerun the previous upstream evaluations.

## Earlier detailed evaluations

The original articles retain their reported outcomes, sources and unsuccessful tests. Read their candidate lists and proposed next steps in the context of the [earlier concept](../history/README.md).

| Evaluation | Detail preserved |
| --- | --- |
| [Wearable integration](wearable-integration.md) | Open Wearables ingest and readback, unsupported metric loss, Home Assistant integration patterns |
| [Inertial sensors](inertial-sensors.md) | Movesense SBEM, device clocks, OpenEarable and self-built logger options |
| [Pressure sensing](pressure-sensing.md) | Moticon text export, synthetic ORPHE packets, calibration and export limitations |
| [Multimodal synchronization](multimodal-synchronization.md) | LSL/XDF drift and dropout checks, media presentation timing and anchor limits |
| [Scientific observation](scientific-observation.md) | LINCE PLUS interchange, asymmetric import/export and unavailable sensor paths |
| [Video analysis](video-analysis.md) | Sports2D availability measurements, pixel-unit mismatch and blocked OpenCap test |
| [Skiing datasets and coaching](skiing-datasets-and-coaching.md) | Data coverage, timing, access, licensing and repeated-attempt protocol |
| [Data formats and commons](data-formats-and-commons.md) | Capture/analysis interchange, timing fidelity, validation and contribution routes |
