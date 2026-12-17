# Capture, analysis and dataset formats

[Home](../../README.md) · [Research](README.md) · [Governance](../concept/governance.md)

> December 2026 feasibility study from the earlier ski-led research. Proposed follow-up in this article is historical. See the [storage and stewardship](infrastructure.md) for the refreshed scope.

A recorder, an analysis engine and a dataset repository need different representations. The December 2026 evaluation generated two synthetic attempts with three sensor streams per attempt, known clock offsets, a dropout and session metadata. It assessed XDF, Parquet, a JSON manifest and Motion-BIDS for distinct roles. The logged environment used Python 3.14.7, NumPy 2.5.5, pandas 3.1.2 and PyArrow 26.0.1.

## Formats and evaluation plan

| Format | Role under evaluation | What the evaluation checked |
| --- | --- | --- |
| **XDF** | Capture and interchange for timed streams | Compared sample values and timestamps with and without clock correction and dejittering. |
| **Parquet** | Columnar storage for analysis | Checked row counts, timestamp precision and numeric values after readback. |
| **JSON manifest** | Session metadata and provenance | Checked schema acceptance on a valid example and a deliberately broken control. |
| **Motion-BIDS** | Research dataset export | Ran the validator and checked how source channels and metadata mapped into the export. |

A separate desk review compared publication options, including Zenodo and Mozilla Data Collective. The software probes used synthetic data.

## Round-trip and validation results

| Reported runtime test | Result | Design implication |
| --- | --- | --- |
| XDF read with pyxdf 1.18.0, clock sync and dejitter disabled | All six streams across two attempts preserved represented float timestamps and payload exactly in both device-clock and epoch-seconds variants. Two clock offset records per stream survived. | Preserve original XDF and document read options. Custom descriptor keys can carry a UTC anchor, but consumers must interpret them. |
| XDF defaults | Applied supplied clock offsets. Dejitter moved sample timestamps by up to 0.236 s in a stream with a 0.4 s gap. | Separate untouched import from corrected analysis. Record every timing transformation and flag gaps. |
| Float64 epoch time | The fixture measured 26 ns error for one nanosecond-resolution timestamp round-trip. Spacing near the tested epoch was about 238 ns. | Preserve integer ticks or timestamps with time base when precision matters. |
| Parquet | Six of six tables retained row counts, UTC nanosecond timestamps and exact float32 payloads in the evaluated writer/reader. | A columnar analysis store is plausible. This export kept units, placement and clock provenance in its manifest. |
| JSON Schema | The expected manifest passed. A deliberately broken one produced three errors. | Add semantic checks for units, hashes, clock plausibility and provenance links. |
| Motion-BIDS | The 37-file export produced zero errors and four warnings on bids-validator 3.1.0, including an unknown-version warning for specification 1.11.2. | Version the conversion and record the specification and validator releases together. |

The version probe yielded three warnings for BIDS 1.11.0 and four for 1.11.2 and 1.12.0, with zero errors for each fixture. For the checked schema, the pressure-type value was rejected and the export used `MISC` with kPa. That needs explicit quantity metadata to recover meaning. Session-level scans used session-relative paths. A default pandas read interpreted the legal `n/a` unit token as missing. Acceptance of an extra video-reference key gave no portability guarantee. Verify both schema validity and the reconstructed content.

## Publication choices

Use XDF as a candidate connected capture/interchange artifact, Parquet for analytics, and Motion-BIDS as a documented research export where the consumer benefits. Keep the original media and native sensor files with versioned references and integrity hashes. A portable manifest should carry quantities, placement, unit conventions, device clocks, mappings and residuals, attempt boundaries, annotation provenance, derivation and per-artifact rights. Restricted operational details and identifying metadata belong behind access controls.

The evaluation considered Zenodo as a deposit and citation route and Mozilla Data Collective for dataset distribution with access and terms to assess. Common Voice is a governance precedent to study. Select a route only after reviewing storage, access, versioning, rights and withdrawal requirements for the actual collection. The Hub contribution workflow still needs to record which sensor streams, video clips and annotations were selected, what the reviewer approved and what entered each dataset version.

Repeat the conversion with a short rights-cleared session with sensor streams and video when one exists. Compare original and reimported metadata and samples, then introduce explicit missing channels, clock resets and rights conflicts as negative controls. Check that participant selection and reviewer decisions constrain the release bundle. Synthetic format tests support software feasibility. The original fixtures, files and validator outputs are outside the wiki.

[XDF specification](https://github.com/sccn/xdf/wiki/Specifications) · [Parquet format](https://parquet.apache.org/docs/file-format/) · [Motion-BIDS 1.11.2](https://bids-specification.readthedocs.io/en/v1.11.2/modality-specific-files/motion.html) · [BIDS validator](https://github.com/bids-standard/bids-validator) · [Zenodo](https://zenodo.org/) · [Mozilla Data Collective](https://mozilladatacollective.com/)
