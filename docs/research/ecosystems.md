# Existing ecosystems and integration boundaries

[Research index](README.md)

A useful movement platform must start by testing what existing tools already do. The preparatory evaluation of Open Wearables (checkout `4fda287`, December 3, 2026; release 0.11.0 noted in the report) deployed a local four-container stack and exercised a synthetic ingest/read path. This demonstrated a reusable provider-normalization capability, not a live Garmin or Apple account integration. The recorded checkout focused on scalar activity/health series, without the required high-frequency inertial channels, video and multi-source session semantics. Those observations are version-specific and should be rechecked before a new implementation.

Home Assistant's integration patterns are particularly instructive: declared capabilities, registries, configuration entries, locality and metadata tests. OMI needs an analogous developer experience, not Home Assistant's device-state model as a direct runtime dependency. Open Wearables may be a component or a more substantial platform foundation if its current extension facilities satisfy the requirements.

| Existing solution | What it offers | Remaining question for OMI |
| --- | --- | --- |
| [Open Wearables](https://github.com/the-momentum/open-wearables) | Provider integration and normalized wearable data | Direct device stream ingestion, cross-source sessions, domain provenance |
| [Endurain](https://github.com/endurain-project/endurain) | Self-hostable activity history and original activity files | Companion raw sensor logs, portable multi-source analyses |
| [GoldenCheetah](https://github.com/GoldenCheetah/GoldenCheetah) | Mature endurance analysis | Reproducible external invocation and attributable outputs |
| [OpenFlight](https://github.com/open-flight/openflight) | Golf capture and analysis | Reliable cross-device event association and external result interchange |
| [OpenAthlete](https://github.com/openathleteorg/openathlete) | Training and coaching workflows | Reuse rather than duplicate coaching features |
| [Open Humans](https://www.openhumans.org/) | Participant-directed personal data and research | Rights, portability and usable integration paths for new sensors |
| [Solid](https://github.com/CommunitySolidServer/CommunitySolidServer) | Independently operated resource storage and access control | Domain-specific sessions, acquisition and operator UX |

The differentiation is a hypothesis. A developer should be able to contribute a sensor integration once, use existing commercial and open data alongside it, and obtain a portable session and result. The Movement Hub should adopt existing implementations where they meet its requirements, contribute improvements upstream where appropriate, and own the application responsibilities needed to make the combined workflow usable.

Sources: December 4 Open Wearables integration evaluation; December 11 existing-infrastructure and analysis evaluations, [evidence register](evidence.md). See the [proposed integration profile](../concept/integration-profile.md) for standards candidates.
