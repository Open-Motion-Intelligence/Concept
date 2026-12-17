# Integrating provider metrics and direct sensors

[Home](../../README.md) · [Research](README.md) · [Movement Hub](../concept/architecture.md)

> December 2026 feasibility study from the earlier ski-led research. Proposed follow-up in this article is historical. See the [current ecosystem synthesis](ecosystems.md) for the refreshed scope.

A workout summary, a heart-rate series and a six-axis sensor log can all come from commercial devices. Their interfaces and timing guarantees differ. The evaluation asked whether Momentum's Open Wearables can handle the provider boundary and which parts of a device integration framework the Movement Hub still needs.

## Candidates and evaluation plan

- **Momentum's Open Wearables** was the provider-ingestion candidate. The evaluation deployed it locally and tested synthetic ingestion, readback and an unsupported metric.
- **Home Assistant** was the architecture reference. Source inspection focused on integration manifests, persistent configuration and registries.
- **OpenEarable** was a direct-sensor example. Source inspection illustrated where BLE and firmware integrations differ from normalized provider APIs. A separate mock contract brought those input paths together for discussion.

## What the local deployment exercised

On December 4, 2026, the evaluation ran Open Wearables at commit `4fda287` with PostgreSQL 18, Redis 8, the FastAPI application and a Celery worker bound to loopback. Scheduled sync, webhook delivery and the frontend were outside the test. The synthetic HealthKit-shaped input had 60 heart-rate samples at 1 Hz, 600 at 100 Hz and one workout with laps. This exercised the backend's own intake and readback. Live OAuth, phone SDK capture and physical sensors were outside the trial.

| Reported runtime test | Result |
| --- | --- |
| Submit and poll for ingest | HTTP 202 queued the request. The worker subsequently processed it. The API-only trial accepted the request without resulting records. |
| Read normalized heart rate | 660 rows and distinct timestamps, including 10 ms spacing for the high-rate portion. Provider zone offset and available window metadata survived. |
| Read aggregate and workout views | One-minute aggregation returned a derived view. The workout with laps was retrievable. |
| Try an unsupported accelerometer metric | The queue accepted the request, but the metric did not persist and sync status did not surface a useful failure. |
| Repeat provider sync | A repeat in the probe hit a uniqueness failure in the worker. The evaluation leaves the scope and cause of repeat/concurrent behavior open. |

**Source inspection.** The evaluated read path stores normalized, typed scalar metrics and time-bounded events. The inspected enum contained 143 scalar series types and lacked arbitrary IMU vectors and pressure. A plugin extension boundary can add application surfaces, while providers use a factory in the core and new series types face a coded response enum. The data read resolution called `raw` returns the finest normalized samples available through that route. It carries no general promise of original device signals. The original deployment also recorded outbound startup telemetry at its default settings. A local deployment must verify effective egress behavior.

## Where each approach fits

Use Open Wearables as the preferred candidate for provider-defined context such as workouts or heart rate. Preserve provider identity, metric semantics, resolution and the acquisition route. Where access terms allow, persist original export files alongside normalized data. Apply admission checks and compare expected with observed readback, especially after retries. A narrow import from provider files remains a fallback.

Home Assistant's inspected architecture offers patterns for manifest-declared capabilities, persistent configuration, stable registries and visible local/cloud dependencies. Adapt these patterns to the Hub's sensor and video workflows. A sensor adapter should declare discoverable devices, live or offline modes, channel shapes, units, expected rates, clock domains and supported versions. Store device identity independently of the connection configuration. Report partial files, unsupported fields and missing timestamps explicitly. Direct sensor examples such as OpenEarable illustrate the BLE/firmware boundary, while [scientific observation](scientific-observation.md) has a separate exchange boundary.

**Inference/design proposal.** The original evaluation also assembled a mock contract with provider context, a direct IMU, a video artifact and a derived output, with native clocks and alignment quality represented separately. It is an input to, and not a substitute for, a versioned Hub contract. Next, exercise duplicate/retried imports, clock reset, missing provenance, permissions and device replacement with two distinct adapter shapes. The report's local service timings are descriptive and give no production sizing or provider reliability guarantees. Original logs and fixtures remain outside the wiki.

[Open Wearables at the evaluated revision](https://github.com/the-momentum/open-wearables/tree/4fda287f017810cd1bd1b550ccf5f17b3ce69d0b) · [Home Assistant at the inspected revision](https://github.com/home-assistant/core/tree/dd2c6bce9863661d1b5efbd1f3c42b6fde3dcab1) · [Home Assistant integration manifests](https://developers.home-assistant.io/docs/creating_integration_manifest/)
