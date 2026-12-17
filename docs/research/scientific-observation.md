# Scientific observation and LINCE PLUS

[Home](../../README.md) · [Research](README.md) · [Historical OpenSki scope](../history/README.md)

> December 2026 feasibility study from the earlier ski-led research. Proposed follow-up in this article is historical. See the [current analysis synthesis](analysis.md) for the refreshed scope.

An instructor's observation and a scientific coding instrument need different levels of structure. LINCE PLUS is a candidate for the latter. It organizes criteria and categories, codes moments or intervals during video review, and provides multi-observer agreement tools. The Movement Hub would keep the underlying session, source clocks, learning goals and cross-session history.

## Candidate and evaluation plan

The evaluation selected **LINCE PLUS 4.2.0** for its video coding and observer-agreement tools. It followed two separate paths. A local headless test exercised synthetic project import, coding and export. A bundled web-parser probe examined whether sensor channels, timing and gaps survived ingestion. The first path informs annotation exchange. The second helps establish what the Movement Hub would still need to handle.

## What exchanged successfully

The December 2026 evaluation used LINCE PLUS 4.2.0 at revision `a5eac1c6`. The report describes a local headless harness that imported a synthetic project, read and wrote codings, and exported observations. This is a **reported runtime test**. The report's CSV comparison found coding instants at 0 ms residual against the synthetic fixture. The extra initial row represented the beginning of the interval series. It establishes fidelity of those exported annotation times, with the synchronization of sensors and video outside that comparison.

Project XML was the path for project ingest. CSV, Theme and GSEQ served as outbound exchanges in the inspected release. The exported project did not preserve the media playlist, and absolute references limit portability. A Hub export should link stable media identities independently and carry a mapping from annotation-local time to the relevant media timeline. An imported observation needs an observer role, codebook version, time basis, point or interval bounds and a link to the attempt. A comparison protocol should check that these survive in the intended direction before any field use.

## Sensor support and deployment limits

The report separately probed the bundled web sensor parser. This pathway and the desktop runtime should be judged separately. The synthetic pressure stream lost all 750 lines without a warning. A drifted stream kept its drift, and a synthetic gap survived as a timestamp discontinuity without a quality flag. The report found the relevant sensor UI path unreachable in the evaluated desktop configuration. Mobile and vendor cloud workflows were outside the verified scope. The report describes browser-side pose and notebook facilities, which were outside the headless exchange benchmark.

Use file exchange with a local-only instance. LINCE PLUS is an independent analysis tool, and its evaluated local service is unsuitable as an internet-facing Hub backend. The report identified GPL-3.0-only at the repository root. Review optional bundling, sample data and model rights separately. The Hub can deliver a minimal manual annotation workflow even if LINCE-specific exchange needs more work.

## Reproducibility and next test

The supplied report, capability matrix, architecture and harness support the account above. The original complete test log, fixtures and machine-readable result files are unavailable in the supplied LINCE materials. Treat the results as reported and reproduce with a newly authored project before relying on them. Test round-trip interval boundaries and code identity, portability of media references, agreement data, support for multiple observers and failure on unfamiliar codes. Keep base playback and observations usable independently of the richer tool.

[LINCE PLUS source](https://github.com/observesport/lince-plus) · [LINCE PLUS 4.2.0](https://github.com/observesport/lince-plus/tree/v4.2.0)
