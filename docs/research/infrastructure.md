# Independent operation, data portability and stewardship

[Research index](README.md)

The strongest baseline is existing software. A December 11 evaluation installed Endurain 0.21.2 and Community Solid Server 7.3.1 in isolated local deployments using synthetic data. The report records 110 checks across preservation, transfer, permissions and recovery. These were multiple installations on one host under one administrator, not independent institutional governance.

## Reported runtime findings

| Case | Observation | Implication |
| --- | --- | --- |
| Endurain original-file transfer | Original hash survived export/import and restoration to another installation | Preserve and test originals instead of creating a new vault by default |
| Solid resource transfer | Derived document moved byte-identically, destination private by default | Re-establish authorization explicitly |
| Scoped access and removal | Endurain and Solid denied further tested access after removal | Access revocation is implementable, not recall of prior copies |
| Restore of old ACL | Old Solid backup reinstated a revoked grant and affected owner access | Restore must reapply and verify current policy before serving data |
| Activity import | Direct upload deduplicated the tested input. Repeated profile import increased the destination count from one activity to two | Verify retry behavior for each operation and prefer an upstream fix |
| Companion data | Endurain activity media accepted images but not arbitrary sensor logs in reviewed flow | Need a supported way to associate non-image companion data |

The report tested minimal TCX, a base speed element and a Garmin TPX speed extension. Their imported per-sample speed arrays contained zeros in all three cases, although the original survived and other fields were read. The test only covers these input shapes on the pinned version. Check semantic readback separately from byte-exact transfer.

## What this means for OMI

The later synthesis recommended a small compose-led bundle and a browser card rather than a new platform. Its evidence is valuable, but the current developer-centric design needs an accessible, coherent service with its own public ingestion interface and domain logic. The decision is to reuse proven components first and build only the missing application responsibilities. The baseline remains a serious alternative; compare development and maintenance effort against it.

A second OMI deployment must prove not only storage portability, but also measurement meaning and method provenance. Independent governance requires separate operators, explicit policies and responsibilities, not merely two containers. The [governance proposal](../concept/governance.md) describes the longer-term stewardship options.

See the [evidence register](evidence.md) for the limits of the reported runtime work. [Endurain v0.21.2](https://github.com/endurain-project/endurain/releases/tag/v0.21.2) · [Community Solid Server v7.3.1](https://github.com/CommunitySolidServer/CommunitySolidServer/releases/tag/v7.3.1) · [Open Humans](https://www.openhumans.org/)
