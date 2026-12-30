# DevPortal

[![CI](https://github.com/PavanKalyan-1718/DevPortal/actions/workflows/test.yml/badge.svg)](https://github.com/PavanKalyan-1718/DevPortal/actions)

Generate a consistent, testable service skeleton without overwriting existing work.

**Status: working local implementation. See limitations below.**

![Implemented architecture](architecture.svg)

## Run and verify

```sh
python3 -m unittest discover -s tests -v
```

## Verified evidence

Run `python3 demo.py` for a reproducible local report. The demo performs real local operations, not cloud deployment or production benchmarking.

2 scaffolder tests passed, including execution of the generated service smoke test. No deployment timing measured.

## Architecture and decisions

Validated slug → Template generator → Service files → Generated tests → Deployment manifest.

The small local core isolates correctness invariants before introducing network services. Tests run without cloud accounts or credentials. All sample inputs are synthetic; employer/client code and data are excluded. This repository contains project code, not employer implementation details.

## Scope still to build

React portal, authenticated API, Java template, live GitHub provisioning, kind deployment, canary/rollback, telemetry stack, and docs assistant are not implemented.

## Next engineering milestone

Add integration tests and realistic failure injection before introducing the distributed components above. Keep benchmark inputs, hardware, methodology, and raw output with any future performance claim. Do not replace missing measurements with target numbers.
