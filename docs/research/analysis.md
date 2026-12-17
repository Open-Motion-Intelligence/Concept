# Reusable analyses and community intelligence

[Research index](README.md)

An existing plugin or notebook is not automatically portable. To reproduce an analysis, a user needs the inputs, units, version, method, parameters, execution environment and interpretation of its outputs. The proposed method/result boundary should wrap existing algorithms rather than duplicate them.

## Reported runtime evaluation

The December 11 analysis experiment executed GoldenCheetah 3.8 and OpenFlight 0.2.0 under one experimental method/result contract. GoldenCheetah's native metrics ran inside an Xvfb-based container over a synthetic 1,200-second ride; the report records average power 212.5 W and normalized power 222.648 W, with an independent Python calculation agreeing closely. OpenFlight's solver returned 278.80 yd carry for a synthetic launch of 167 mph, 10.9 degrees and 2,686 rpm. Three runs returned byte-identical results in the tested configuration. The report records 21/21 pipeline stages, 33 passing tests and 29/29 negative controls. These are tests of a historical wrapper and synthetic inputs, not evidence of measured real-world flight accuracy or a production plugin service.

A unit mismatch can yield a plausible but incorrect result; the contract should reject it rather than guess. The prior work also showed operational friction in headless GoldenCheetah import and implicit units in the solver. Upstream fixes or documented invocation paths are preferable to forks.

## Proposed boundary

![Validate an authorized input subset, run one reviewed versioned method, and preserve the result with its provenance and limits.](../../assets/analysis-flow.svg)

Method execution near the data, with explicit resource and network limits, is a candidate. The earlier restricted-container test was not a hardened sandbox. Year one should execute one reviewed method and preserve its result; arbitrary community code, marketplaces and automated execution of untrusted methods are out of scope.

## Path to sovereign AI

Combined measurements, histories and derived results provide a richer basis for independent analysis than a single isolated sensor. In the long term, communities could use appropriately authorized datasets to train and evaluate their own models, including sport-specific or cross-sport methods. Data quality, bias, privacy, rights and validation are necessary. The first release creates the technical foundation, not a trained model or diagnostic system.

Sources: [GoldenCheetah](https://github.com/GoldenCheetah/GoldenCheetah), [OpenFlight](https://github.com/open-flight/openflight), [RO-Crate](https://www.researchobject.org/ro-crate/). See [evidence register](evidence.md).
