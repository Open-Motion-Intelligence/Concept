# Independent and accessible sensor hardware

[Research index](README.md)

Hardware openness and data accessibility are separate properties. A commercial device may have a useful documented local API; open hardware may require assembly, calibration and custom firmware before it produces trustworthy data. A successful integration needs acquisition, a decodable format, device identity and timing metadata, not merely a parts list.

## Inertial sensing

The December 4 evaluation compared Movesense Flash, XIAO nRF52840 Sense with N3-style firmware, OpenIMU-MiniLogger and other candidates. Movesense's documented logging/fetch path and Python decoder were exercised on an upstream sample: the report records 1,596 decoded records, with an effective rate of about 50 Hz. This establishes a file-format path, not physical accuracy or radio behavior. A firmware build for OpenIMU-MiniLogger succeeded on the reviewed Arduino target, but was not flashed; the IDF variant did not build on the tested toolchain.

The proposed first reference path is a low-cost ESP32-based IMU (specific board and firmware to be selected). This is not the same board as the earlier nRF52840 investigation, and those findings do not verify its firmware. Evaluate the intended sample rate, raw timestamps, sequence numbers, offline buffering, clock drift and calibration before committing. Bangle.js and Movesense are useful adjacent developer communities rather than dependencies.

## Pressure sensing

A separate evaluation parsed an upstream Moticon OpenGo text export (1,695 rows, 53 columns; 100 Hz and 16 pressure channels per foot reported). It also decoded a synthetic ORPHE packet. These establish import possibilities, not pressure calibration, affordability or field behavior. The Moticon library reads exported text/gait reports, not a proprietary native `.opensgo` container. Low-cost FSR arrays may measure relative loading, but should not be advertised as calibrated biomechanical instruments. Open force-plate projects such as [Open-FP](https://github.com/open-flight/open-fp) are interesting future candidates, not required hardware for the first workflow.

## What the adapter must preserve

Sample time and clock identity, sensor axes and units, device/session ID, firmware, acquisition method, gaps, original bytes and calibration status. Reusing an integration across sports does not make different mounting positions equivalent. An IMU can record wrist motion in golf and foot/leg movement in running, but analysis and placement need separate validation.

Source pointers: [Movesense API](https://www.movesense.com/docs/esw/api_reference/), [Bangle.js](https://www.espruino.com/Bangle.js2), [Nexus N3 Dot](https://github.com/Nexus-N3/nexus-n3-dot), [Moticon OpenGo](https://moticon.com/opengo/software). Historical findings and caveats are listed in the [evidence register](evidence.md). No hardware procurement or physical tests are claimed.
