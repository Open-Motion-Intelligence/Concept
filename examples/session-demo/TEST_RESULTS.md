# Local test results

Reproduced on 17 December 2026 on Windows with Python 3.10.4. The example uses generated synthetic fixtures and the Python standard library.

```text
test_alignment_and_transfer (test_demo.DemoTests.test_alignment_and_transfer) ... ok
test_ambiguous_match (test_demo.DemoTests.test_ambiguous_match) ... ok
test_bad_units_header (test_demo.DemoTests.test_bad_units_header) ... ok
test_extrapolation (test_demo.DemoTests.test_extrapolation) ... ok
test_insufficient_anchors (test_demo.DemoTests.test_insufficient_anchors) ... ok
test_missing_match (test_demo.DemoTests.test_missing_match) ... ok
test_tamper (test_demo.DemoTests.test_tamper) ... ok

----------------------------------------------------------------------
Ran 7 tests

OK
```

The CLI generated a new bundle in a temporary directory. All five files matched [the reference bundle](expected) byte for byte, including the three source files, manifest and result. The transfer test copied the bundle and verified SHA-256 digests and input references. Reporting LF line endings makes the checked-in references reproducible across operating systems.

The original drafting run reported validating the manifest with `jsonschema`. The migration environment checked the subset of schema keywords used by the fixture separately and rejected an invalid digest. Its package source did not supply a full JSON Schema validator. These checks cover local fixture alignment and export. Physical capture, vendor services, participant data and independent server deployment remain outside the experiment.
