# CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT — Quickstart

Governing spec: [spec.md](spec.md).

## Scenario: the served surface accounts for the measured REST universe

Rows: `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R006` to
`CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R006.1`.

```bash
pytest tests/test_surface_contracts.py
```

Expected: every test passes (planned: the regenerating change adds
`tests/test_surface_contracts.py`; the scenario is red until then). The
client's `(verb, path)` set covers the measured Home Assistant REST
universe, every operation is served by exactly one typed tool with its
contract, link and location, and a second generation pass is
byte-identical to the committed surface.
