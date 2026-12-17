# Vision and use cases

[Home](../../README.md) · [Architecture](architecture.md) · [Research](../research/README.md)

## The structural problem

Hardware innovation and user agency are connected. If a new sensor requires an app, a cloud service, accounts, storage, analytics and long-term maintenance, small developers face costs unrelated to their distinctive hardware. When vendors own the entire chain, users can become dependent on their continued operation. Even functional hardware can become difficult to use when a service shuts down. The [Rebble community's account of preserving Pebble services](https://rebble.io/2018/07/01/rebble-era.html) illustrates why long-term device usability matters. An independent integration path from the outset can reduce this risk for compatible devices, though it cannot unlock every closed device or replace unavailable firmware or keys.

## Who it is for

The primary community is independent movement and sports hardware developers, open-hardware maintainers and makers. Examples include people contributing to OpenFlight or Bangle.js, or developing sensors with Movesense or ESP32-class microcontrollers. The initiator has been in contact with the OpenFlight developer community. Future outreach and developer walkthroughs should establish where a shared integration would help. Partner participation, endorsement and demand remain unconfirmed. Athletes and organizations using the equipment are the downstream beneficiaries.

## Independence at every layer

![Users can combine compatible devices, choose an operator, and run independent methods on authorized data. The result remains portable.](../../assets/independence.svg)

Unlike a vertical vendor stack, options can be combined or exchanged at each layer where access and compatibility allow. No central OMI identity or relay should be mandatory.

## Concrete developer journey: a motion sensor

A developer builds a low-cost inertial sensor using an ESP32 and an appropriate accelerometer/gyroscope. Rather than build a separate cloud, the developer documents the device's sample format, units, coordinate frame, clock and export or upload mechanism. An OMI adapter validates the data and associates them with a session. The user retains the original recording and can choose an operator.

| Application | Existing context | Independent measurement | Potential analysis |
| --- | --- | --- | --- |
| Golf (preferred initial candidate) | OpenFlight or Garmin R10 shot metrics, where accessible | Wrist-mounted IMU | Relate movement phases and shot outcomes; requires a reliable event anchor |
| Running (illustrative reuse) | GPS/activity export | Same IMU integration, different placement | Examine stride timing or movement patterns in context |
| Cycling (previous technical reference) | FIT activity or power/cadence | Independent IMU or wheel sensor | Relate motion and mechanical performance; compare source meanings |

These are examples, not integrations already supported. Sensor calibration and placement, acquisition rights, timing and analytical validity differ by sport. Golf is a candidate for the one planned complete workflow; cycling research supplies prior technical evidence, not an additional committed pilot.

## Why another open-source project?

Open Wearables addresses provider data access; Endurain supports activity history; GoldenCheetah provides independent analysis; OpenFlight provides sport-specific capture and ballistics. These solutions already provide substantial capabilities and may be the basis of OMI. The remaining hypothesis is that a common ingestion and session layer, portable results and a user-friendly independently operated platform can make *combinations* practical without custom integration for every device and sport. This must be tested against a no-OMI baseline. Reuse beats duplication.

## Long-term intelligence

Synchronized, authorized combinations of measurements can support analyses across sessions and devices. Results should themselves be reusable inputs, with source and method provenance. In the longer term, voluntary and appropriately governed data contributions could support open datasets, independent model training and evaluation, and personalized feedback. None of these requires publication of personal recordings by default, and no new model training is required for the initial development scope.
