# Video review and optional pose analysis

[Home](../../README.md) · [Research](README.md) · [Historical OpenSki scope](../history/README.md)

> December 2026 feasibility study from the earlier ski-led research. Proposed follow-up in this article is historical. See the [current analysis synthesis](analysis.md) for the refreshed scope.

A video timeline is useful before any pose estimate is available. To decide whether automated pose should be on the initial OpenSki path, the December 4, 2026 evaluation measured output availability and conversion fidelity with Sports2D and inspected alternatives for local processing.

## Candidates and evaluation plan

| Candidate | Why it was included | What the evaluation covered |
| --- | --- | --- |
| **Sports2D** | A CPU-capable route from local video to 2D keypoints. | Ran the bundled demo, a downscaled copy and a public slalom clip. Measured keypoint coverage and checked what survived export and conversion. |
| **OpenCap Monocular and Core** | Candidate routes to richer motion analysis. | Inspected the local standalone path and the API-session workflow. Monocular inference was blocked by the compute and model requirements. |

The tests focused on whether pose output would be available and usable for review. The skiing clip had no manually verified pose labels for an accuracy comparison.

## Availability under the tested settings

**Reported runtime test.** Sports2D 0.8.35 at `b0f77da` ran headless in Python 3.12 using CPU/OpenVINO and balanced Body_with_feet mode. It wrote one person's pixel TRC with 22 named output markers. Interpolation was disabled for the availability comparison. A frame counted when it had at least eight valid keypoints in the output. This is a coverage measure.

| Input | Frames meeting the threshold | Conditions |
| --- | ---: | --- |
| Bundled demo | 169 / 230 | 1768 × 994, 30 fps |
| Downscaled copy of the demo | 157 / 230 | 320 × 180, same content |
| Public slalom clip | 13 / 1,287 | 1280 × 720, approximately 29.97 fps, stock thresholds |
| Selected one-second slalom window | 0 / 30 stock, 30 / 30 relaxed | Same source, changed keypoint likelihood to 0.05 and average likelihood and count thresholds to zero |

The stock slalom run took about 321 s wall clock on the evaluation's four-vCPU machine and had an initial run of 664 frames without output. The relaxed probe emitted points at a median estimated subject extent of about 93 pixels. This shows that filtering and subject scale merit investigation. The run had no manually verified ground truth, so continuous output gives no accuracy measurement. A single clip cannot establish expected coverage across instructors' camera setups, occlusion, equipment or snow conditions. [Sports2D evaluated revision and package demo](https://github.com/davidpagnon/Sports2D/tree/b0f77da5dbd3fc548cee1fb26508deb6ef57b60c) · [Source clip and attribution](https://commons.wikimedia.org/wiki/File:Erika_Terai_als_voorloper_bij_de_slalom_wedstrijd,_-8_feb_2013_a.webm)

## What survives conversion

An experimental neutral record preserved marker ordering and missing values through TRC and CSV re-emission. The comparison covered 7,370 non-null coordinate values from the demo and 546 from the ski clip. It reported zero maximum coordinate delta and zero null-pattern mismatches. The pixel TRC declared metres in its header. The converter used the export type to retain pixel units, with image axes and an uncalibrated flag. Per-keypoint confidence was unavailable in the tested TRC.

The ski conversion recomputed time as frame index divided by container FPS. Its maximum delta against the rounded TRC timeline was about 42.9 ms. PTS was unavailable to that converter, so the resulting time is an estimate. For integrated use, link each derivative to its source clip and presentation timestamps, and record input resizing, coordinate frame, model identity, thresholds and interpolated values explicitly.

## Alternatives and next experiment

**Blocked/not tested.** The inspected OpenCap Monocular standalone path had a documented local-code route. The evaluation host lacked CUDA and required WHAM and model assets, so end-to-end locality and inference remained untested. The Core workflow based on existing API sessions answers a different question from local inference on arbitrary clips. The inspected Monocular root license was PolyForm Noncommercial. WHAM and required body-model assets have separate terms. Inspect them before redistribution or deployment. Sports2D dependency code licenses likewise do not establish the terms of each model checkpoint. [OpenCap Monocular at inspected revision](https://github.com/utahmobl/opencap-monocular/tree/48e94562e3de7578e7c491c0fe9674821f2da181) · [OpenCap Core](https://github.com/opencap-org/opencap-core/tree/e5d29f12e725a2e14e6e4e85617834685f738753)

Prioritize aligned playback and manual observations. Evaluate optional pose on rights-cleared clips at controlled distances and camera angles with manually labeled frames and separate reports for coverage, localization error and temporal stability. Compare against sensor and video evidence for the specific instructor task. Retain failure intervals and exclude unreliable outputs from downstream measures. The wiki includes the method and aggregates. Footage, weights and clip-derived outputs remain outside it.
