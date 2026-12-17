# Movement Hub: target architecture

[Home](../../README.md) · [Integration profile](integration-profile.md) · [Governance](governance.md)

![Complete conceptual architecture](../../assets/omi-overview.svg)

## Design intent

The Hub is intended to be a usable application, not only a file format or deployment recipe. It includes a thin but real domain backend and user interface. The design is reuse-first: existing identity providers, databases, object storage, integration backends and analysis libraries can supply capabilities. Own code is justified where it joins those capabilities into a coherent workflow. No choice of programming language, storage engine or service topology is finalized.

| Layer | Candidate reuse | OMI responsibility |
| --- | --- | --- |
| Acquisition | Open Wearables, existing recorder apps, documented device SDKs | Open ingestion interface, adapter declarations, validation, destination configuration |
| Identity | Existing identity/authentication frameworks | Device credentials, session ownership, integration-specific authorization and account linking |
| Storage | Relational DB and object storage; optionally existing activity stores or Solid | Session index, source metadata, original-file references, exports and consistency |
| Synchronization | LSL/XDF for compatible live workflows; existing timestamps | Clock mappings, event association, uncertainty and missing data |
| Analysis | GoldenCheetah, OpenFlight and other existing methods | Versioned method/result contract, reviewed execution, input authorization and provenance |
| UI | Existing frameworks and suitable components | Device setup, history, session views, explicit data sharing and export |

## Data flow

1. A device, adapter, file or mobile recorder captures source measurements. A gateway may buffer offline and upload later.
2. An authorized ingestion endpoint validates declared media type, limits and metadata, assigns source identity and records a digest of original bytes. Failed or unsupported inputs remain explicit errors, not silently coerced measurements.
3. The Hub associates sources with a session or event; it preserves native time and units and records any mapping to a common clock. Originals remain separate from derived data.
4. A reviewed method receives only the data authorized for the requested purpose. Its version, input digests, parameters, output units and limitations travel with the result.
5. The user can export originals, session metadata and results in documented formats. A destination instance re-establishes identity and permissions rather than blindly inheriting source credentials.

## Deployment profiles

A managed pilot and a separately administered reference deployment should run the same public software and interfaces. A managed service lowers adoption barriers; organizations and technical users can operate independently. The Hub must not require OMI-hosted identity, central telemetry or a relay. Private home networks require an explicit reachable path or local file delivery; automatic remote upload to every installation is not assumed.

Future selective sharing and multi-destination ingestion should require separate explicit authorization per destination, not automatic mirroring. Each copy has its own lifecycle; revocation cannot recall copies already obtained.

## Decision gates

- Evaluate the existing-stack baseline (Endurain plus existing analysis and storage) before building domain functionality. If it meets an acceptance case, use it or extend it upstream.
- Choose one initial persistence profile; a backend interface is a design intention, not a promise of interchangeable databases in year one.
- Start with file-based ingest and one documented independent device path. Adopt existing mobile capabilities where practical; a universal smartphone app is out of scope.
- Select existing authentication components but implement and test the actual domain permission model. Do not equate authentication with authorization.
- Do not expose unreviewed third-party analysis code to participant data. Local or isolated execution requires additional security testing.

The historical architecture review established a useful benchmark for composing existing products. The current scope includes a usable Hub for independent hardware developers, with implementation limited to responsibilities the baseline leaves uncovered. See the [design decisions](../decisions.md), [infrastructure research](../research/infrastructure.md) and [roadmap](../roadmap/README.md).
