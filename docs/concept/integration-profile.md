# Open integration profile — design draft

[Home](../../README.md) · [Architecture](architecture.md) · [Example](../../examples/session-demo/README.md)

This is a proposal for a small interoperability profile, not a new international standard or a supported API. Its purpose is to let new devices connect without a proprietary backend and preserve enough information for later analysis and migration.

## Reuse first

- [IEEE 1752.1 / Open mHealth](https://standards.ieee.org/ieee/1752.1/6982/) is a candidate for activity-related measurements and metadata; map actual requirements before adopting a profile.
- [Health Connect](https://developer.android.com/health-and-fitness/health-connect/data-types) and [Open Wearables](https://github.com/the-momentum/open-wearables) are candidates for accessible commercial activity data.
- FIT, TCX, GPX, CSV and existing vendor exports should remain first-class originals. For continuous signals, evaluate LSL/XDF where appropriate; do not force sensor streams into activity-summary schemas.
- [BagIt](https://www.rfc-editor.org/rfc/rfc8493.html) and [RO-Crate](https://www.researchobject.org/ro-crate/specification/1.2/) can support packaging and provenance; do not invent a replacement without a concrete gap.

## Minimal developer contract

| Field group | Required meaning |
| --- | --- |
| Identity | Adapter name/version, instance-local device/source identifier, firmware where known |
| Acquisition | Capture method, original file format, sample ordering, sampling rate or irregular intervals |
| Measurement | Channel name, physical quantity, explicit unit, coordinate frame and calibration status when relevant |
| Timing | Native timestamp/clock ID, reference clock, known anchors, mapping parameters, uncertainty and gaps |
| Session | Session identifier, optional events with individual IDs and source associations |
| Provenance | Original digest, measured/derived/simulated/estimated status, transforms and method version |
| Rights | Visibility and purpose metadata, source restrictions where known; enforce permissions separately |

A prospective HTTPS ingestion API could accept a session declaration plus separately uploaded original payloads. Versioned schemas, size limits, scoped device tokens, idempotency and error reporting are required design work. A Bluetooth recorder or a file adapter can implement the same semantic profile without knowing the storage backend. No live endpoint exists yet.

## Clock semantics and method contracts

Native device time is not necessarily UTC, and receipt time is not measurement time. Given independently established anchor pairs, an affine mapping can model an offset and a rate difference. Report residuals and uncertainty; refuse unsupported alignment when there are no anchors or when ambiguity remains. See [synchronization research](../research/synchronization.md).

An analysis method should declare accepted channels, units, minimum quality and version, and return a result that references its inputs and parameters. Distinguish derived quantities from raw measurements. Avoid assuming that a plugin interface alone confers portability or safe execution.

The [synthetic example](../../examples/session-demo/README.md) includes a deliberately small JSON Schema and an export preserving three original files: shot events, motion events and clock anchors. Its fixture profile illustrates the semantics. Mappings to IEEE, BagIt and RO-Crate remain candidate work.
