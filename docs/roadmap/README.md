# Proposed development roadmap

[Home](../../README.md) · [Research](../research/README.md)

One complete developer-to-user reference workflow is the primary objective of the first twelve months. The full multi-sport ecosystem is a long-term direction. This is a proposed plan, not an awarded fellowship or funded commitment.

| Quarter | Planned work | Evidence of completion |
| --- | --- | --- |
| Q1 | Approach hardware communities such as OpenFlight and Bangle.js; seek independent pilot operator; evaluate reuse candidates and standards; select feasible workflow | Documented requirements and developer feedback if obtained; baseline comparison; draft integration profile, ingestion API and fixtures |
| Q2 | Implement self-hostable Hub with accounts, ingestion and session view; integrate one affordable independent IMU alongside existing data | Developer can follow a documented adapter path; originals and provenance retained; measured or estimated alignment explicitly marked |
| Q3 | Operate limited managed pilot after privacy/security checks; demonstrate combined measurements and one reusable analysis; attempt independent deployment and transfer | Working pilot with eligible consenting participants if recruited; export/import integrity and permissions tests; no mandatory OMI service |
| Q4 | Evaluate onboarding, fidelity, timing and portability; release source, guides, tests and relevant upstream contributions | Reproducible workflow, limitations, cost/maintenance record, recovery drill, handover and stewardship options |

## Reference workflow and acceptance

The preferred candidate is shot data from an accessible launch monitor plus an independently recorded ESP32-based IMU. Choose it only if legitimate access and a reliable common event anchor can be established. If not, use a feasible continuous-activity workflow with equivalent acceptance criteria; the historical cycling experiments are useful groundwork. No requirement to buy many devices or implement multiple sports.

The reference workflow passes when a developer can follow the documented path from two original inputs to one session view. Compare file digests, counts, units and provenance across export and import. Retain the two native timebases, report alignment quality and reject at least one ambiguous event association. Record the input digests, method version and output units for one reviewed analysis.

On a separately administered installation, use a fresh local account, verify private-by-default behavior, and run the same workflow with the managed service unavailable. Test that a revocation blocks a later read and that a restore does not bring back the withdrawn grant. Measure how long a developer takes to onboard and which steps require help. Report any unmet criteria alongside the result.

## Not in the initial scope

Universal device support, general mobile app, complete federation, production-scale public cloud, marketplace for arbitrary code, clinical analytics, new AI model training, comprehensive coaching, a public personal-data corpus or a legally established data trustee. These remain possible future directions, not year-one promises.

## After the first release

Grow reusable integrations and methods across sports, establish sustainable operating and contribution practices, and explore optional managed hosting and support. Seek separate funding and partners for independent data stewardship and governed data collaboration. Community-developed AI can follow when appropriate rights, data quality and validated workflows exist.
