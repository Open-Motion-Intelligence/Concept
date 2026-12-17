# Reference workflows: golf and continuous activity

[Research index](README.md)

## Golf: proposed initial workflow

The aim is to demonstrate an independent IMU integration alongside existing launch-monitor data, not to build a new golf simulator. An affordable ESP32-based IMU is a candidate. OpenFlight or a Garmin R10 may provide existing shot measurements through legitimate, documented paths. A developer supplies one integration; a user can relate independent motion to shot outcomes. The same integration could be reused in running or other sports with different placement and analysis.

A December 11 desk check reviewed the documented Garmin Golf driving-range CSV path but found no published column schema or guarantee of a shared event timestamp. Inspected Garmin CSV timestamps had one-second local-time resolution and no explicit offset. At the pinned OpenFlight revision the inspected JSONL used local timestamps without explicit UTC offsets, and reviewed sample shot records lacked impact timestamps. These are observations of specific paths and samples. Matching a real shot to an independent motion event needs a rights-cleared export, a shared trigger or clock anchor, and explicit bounds on matching error. A shot's order alone cannot establish that match. [Garmin Golf export guide](https://support.garmin.com/en-US/?faq=pit4ClEw6f019Cbs3Uhw59) · [OpenFlight source reviewed](https://github.com/open-flight/openflight/tree/cb5229eed6707e61666c1e70a46e256b0e738b72)

## Cycling: earlier technical reference

A prior runtime evaluation tested synthetic FIT, TCX and GPX on Endurain 0.21.2 and imported synthetic FIT files into GoldenCheetah 3.8 through a containerized GUI. The report records ten byte-exact originals, preserved power/cadence/heart rate in the selected comparison, and a speed discrepancy (file 8.0 m/s vs GPS-derived approximately 8.24 m/s). Its synthetic BLE decoding chain handled counters rolling over, dropped packets, gaps and clock drift, then generated FIT for import. No real BLE hardware was exercised. The source review of OpenTracks found GPX/KML/KMZ/CSV export rather than FIT at the inspected revision.

This is useful evidence of why source meanings and acquisition timestamps must travel with files. Existing tools already support ordinary activity analysis. OMI's additional value must be demonstrated by a second independent source, portable metadata/results and a usable developer-to-user workflow. Cycling remains a potential fallback if golf event association cannot be established; it is not a second promised demonstrator.

## Acceptance gates

A real sensor/export path with rights to use the data; explicit clock or event alignment and its uncertainty; original-file integrity; a reproducible combined result; independently operable destination; developer usability feedback. The [roadmap](../roadmap/README.md) defines the initial scope. See the [evidence register](evidence.md) for the archived experiments and their limitations.
