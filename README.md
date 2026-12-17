# OpenMotionIntelligence

**Shared infrastructure for independent movement technology**

*Your movement. Your data. Your intelligence.*

A new movement sensor should not require an entirely new software ecosystem. Small hardware developers often have to build and maintain their own apps, accounts, data services and analysis tools. At the same time, people who buy connected devices can lose access to their measurements or device functionality when manufacturers change or discontinue services.

OpenMotionIntelligence (OMI) is an initiative to address both problems. The proposed **Movement Hub** is a shared open-source platform for commercial wearables, existing open hardware and newly developed or self-built sensors. It should make independent devices useful alongside equipment people already own, without making every developer responsible for an entire software stack.

![OMI concept: hardware, integration, Movement Hub deployment choices, and independent analyses](assets/omi-overview.svg)

*Target architecture. The same software and interfaces are intended to support multiple independently operated instances.* [Full-size diagram](assets/omi-overview.svg) · [Editable Graphviz source](assets/omi-overview.dot)

## What this makes possible

A maker developing an ESP32-based inertial motion sensor could implement one adapter. Golfers could combine wrist-motion recordings with shot data from an accessible launch monitor; runners could reuse the sensor integration to examine stride patterns alongside GPS data. The sensor placement, clock alignment and sport-specific interpretation would still need validation. The goal is to make these combinations practical without repeatedly building bespoke apps and data pipelines.

The same principle applies to pressure insoles, video, heart-rate sensors, and other modalities: **integrate once, reuse across sports**. Combining complementary measurements enables independent statistical analysis, reusable algorithms and, over time, community-developed AI models using data people and communities govern.

## Why build OMI when open-source tools already exist?

Projects such as [Open Wearables](https://github.com/the-momentum/open-wearables), [Endurain](https://github.com/endurain-project/endurain), [GoldenCheetah](https://github.com/GoldenCheetah/GoldenCheetah) and [OpenFlight](https://github.com/open-flight/openflight) already solve substantial parts of the problem. OMI is not intended to replace them. The opportunity is to connect their capabilities with directly accessible and new hardware, preserve measurement meaning across tools, and make the resulting workflow usable on independently operated infrastructure.

[Home Assistant](https://www.home-assistant.io/) demonstrates the value of a shared integration ecosystem: devices from different sources can be useful together. OMI aims to apply that pattern to movement data, while accounting for sessions, high-frequency signals, independent clocks and portable analyses. If an existing component already meets a requirement, reuse it or contribute upstream rather than duplicate it.

## One platform, independent operators

- **Managed service:** lower the entry barrier for people who do not run servers. Start with a limited pilot, not a production-scale public service.
- **Organizational instance:** allow clubs, universities or other organizations to run the same platform under their own rules.
- **Personal instance:** enable technically experienced users to self-host.

Open interfaces and portable data must make the OMI-operated service optional. Personal measurements are private by default; sharing for research or AI is a separate choice. Independent data stewardship or trusteeship is a potential later institutional model, not an existing service.

## Current status

**Pre-implementation of the integrated Movement Hub.** Preparatory work includes AI-assisted source reviews and component-level experiments with synthetic data or upstream sample fixtures. The findings establish useful reuse paths and specific technical gaps, not a validated product or market demand. There is no integrated Hub, public pilot, confirmed partner, or trained movement model. The [small synthetic example](examples/session-demo/README.md) is a standalone design exercise, not a Hub prototype.

## Explore the project

| Start here | Content |
| --- | --- |
| [Vision and use cases](docs/concept/vision.md) | Problem, intended community, differentiation and hardware examples |
| [Target architecture](docs/concept/architecture.md) | Full system, boundaries, operating models and open decisions |
| [Integration profile](docs/concept/integration-profile.md) | Draft developer contract and existing standards |
| [Governance and maintenance](docs/concept/governance.md) | Data control, portability, operator responsibilities and future stewardship |
| [Research index](docs/research/README.md) | Technical findings, evidence status and limitations |
| [Runnable example](examples/session-demo/README.md) | Synthetic two-source alignment and portable bundle |
| [Development roadmap](docs/roadmap/README.md) | Proposed twelve-month reference workflow and acceptance gates |
| [Design decisions](docs/decisions.md) | Current choices, evidence and what would change them |
| [About](ABOUT.md) | Initiator and links to previous public research |

## Participate

Feedback from independent hardware developers, maintainers and people using movement sensors is welcome: what data can your device expose, what software do you currently maintain, and what would make a shared integration worthwhile? See [contribution guidance](CONTRIBUTING.md). This initiative is at the concept stage; no third-party endorsement or funding award is implied.
