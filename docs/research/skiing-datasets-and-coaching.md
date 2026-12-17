# What an OpenSki dataset could add

[Home](../../README.md) · [Research](README.md) · [Governance](../concept/governance.md)

> December 2026 feasibility study from the earlier ski-led research. Proposed follow-up in this article is historical. See the [current reference workflows](demonstrators.md) for the refreshed scope.

A dataset for movement learning needs to link an observation to the movement it describes and preserve the conditions under which attempts can be compared. The December 2026 investigation compared ski coaching studies, pose labels and adjacent field sensor datasets for modality, timing, access and reuse terms. Access findings describe the evaluation's scope.

## Resources and evaluation plan

**SkiTechCoach and SoleCoach** were the coaching-study references. The evaluation examined what their papers and project pages established about modalities and feedback and looked for reusable assets. **EPFL Ski 2DPose and Ski-Pose PTZ** were the pose references. The evaluation loaded the available 2DPose labels and assessed PTZ from published material. **Two Zenodo deposits** provided field-data comparisons. One workbook was audited for timing and signal content, while the other was assessed from metadata. A separate synthetic session tested whether a proposed OpenSki record could link streams, attempts and observations.

| Resource | What the evaluation established | Reuse boundary |
| --- | --- | --- |
| SkiTechCoach | Documented multimodal indoor simulator study with 3D pose, insole pressure and expert comments. A downstream paper describes two feet at 50 fps, with 16 pressure and 6 IMU channels per foot. | The original full text was inaccessible in the probe, and no dataset release was found in the checked repository/deposit search. |
| SoleCoach | Public abstract reports 26 alpine skiers and 387 expert comments using insoles and IMUs. | The probe was blocked from full text and did not verify collection setting or metrics. The inspected project page checkout provided no dataset or model. |
| EPFL Ski 2DPose | Evaluation loaded public labels and metadata for 16 source videos, 158 splits and 1,982 annotated images. | Pose reference. Label/derived-image rights were unstated in the inspected material. |
| EPFL Ski-Pose PTZ | Dataset page and paper describe calibrated multiview annotations from competitive giant slalom. The paper describes six subjects and two runs each. | Request-mediated access in the survey. Page image counts and the paper's labeled split counts did not reconcile. |
| Zenodo ski data deposits | One workbook was loaded from Skiing Data Analysis. A separate alpine kinematics deposit was assessed at metadata level. | Adjacent field-data references with different modalities and annotation purposes. |

[SkiTechCoach paper](https://doi.org/10.1145/3728423.3759413) · [Hirano et al. follow-on paper](https://openaccess.thecvf.com/content/WACV2026W/CV4WS/html/Hirano_Reference-based_Positive_Ski_Coaching_using_Foot_Pressure_and_MLLMs_WACVW_2026_paper.html) · [SoleCoach paper](https://doi.org/10.1145/3772318.3791181) · [EPFL Ski 2DPose](https://www.epfl.ch/labs/cvlab/data/ski-2dpose-dataset/) · [EPFL Ski-Pose PTZ](https://www.epfl.ch/labs/cvlab/data/ski-poseptz-dataset/) · [Skiing Data Analysis](https://zenodo.org/records/22068548) · [Alpine skiing kinematic data](https://zenodo.org/records/18468439)

## What the inspected labels and signals show

**Reported runtime test.** All parsed EPFL Ski 2DPose images had 24 keypoints including ski and pole points. 72.6% had at least one occluded joint. Coordinates were normalized and visibility was explicit. Per-split time bounds and local frame indices were present. Per-frame timestamps and FPS were absent from the inspected metadata. The count of 158 parsed splits is used here because the published discipline counts do not sum to that total.

The inspected workbook contained 30,792 acceleration rows per device for two devices over 311.3 s (about 98.9 Hz). The audit reported 65.9% of consecutive timestamp deltas at or below 1 ms and a 271 ms maximum gap. Device time and GNSS dates also disagreed. These patterns make the source useful for testing provenance handling. The average rate alone gives weak evidence about the accuracy of individual sample times.

The follow-on SkiTechCoach paper describes a separate labeling trap. Coaches could pause video to give feedback, making comment time an ambiguous locator for the turn discussed. Store comment creation time separately from the point or interval in the attempt to which it refers. Retain the observer's confidence and codebook version.

## Collection and benchmark proposal

Collect repeated attempts on a known exercise with a stated learning goal. Record conditions and device placement, and use video and sensor readings with explicit alignment and quality flags. Capture expert observations as evidence-linked notes with a target interval and allow uncertainty or disagreement. If pressure is unavailable, label the missing modality and retain comparability within the remaining setup. For an eventual benchmark, report missing modalities and alignment quality, and split by participant or other independent unit where appropriate to avoid sharing near-identical attempts across train and test.

A synthetic schema check passed with four streams, two attempts, three annotations and 3,000 inline samples. The evaluation's negative controls caught eight seeded faults in its fixture/invariant harness. This supports representing and validating the workflow shape, with actual collection, model accuracy and participant rights still to be evaluated. Establish collection permissions, independently review rights for code, data, footage and weights, and trial the protocol with a small consented group if funded. The original workbook, annotations and test fixtures remain outside the wiki.
