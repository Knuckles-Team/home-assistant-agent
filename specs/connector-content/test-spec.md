# CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R002` | `tests/test_action_discovery.py::test_no_action_router_registrars_remain` | The server module defines only `register_kg_tools`. |
| T-003 | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R003` | `tests/test_live_shapes.py::test_service_domain_lists_services_as_a_mapping` | A mapping of services, a state-only logbook record and a panel with its own `url_path` all parse. |
| T-004 | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R004` | `tests/test_ontology_extends_core.py::test_pack_declares_no_core_term` | The served Turtle declares none of the listed core terms. |

## Row test entries

- `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R005`: `tests/test_scion_0_17.py::test_the_scion_sdk_0_17_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.17.1,<0.18, reads uv.lock for a resolved 0.17.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
- `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R006.1`: `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned; the regenerating change adds the test): every listed operation is served by exactly one typed tool with its contract, link and location, and a second generation pass is byte-identical to the committed surface.
- `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R007`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.


## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R005` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R005` (the bound test fails when a pin leaves the 0.17 line or the lock resolves another line) |
| `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R006.1` | n/a: the generation validates the pinned REST API documentation before any surface change | n/a: the generation input is the pinned documentation; a missing or unparsable source refuses the generation before any surface changes | n/a: regeneration is a single build-time pass; no runtime state | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R006.1` (a partially regenerated surface is never committed; the pass is all-or-nothing and the suite must stay green) | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R006.1` (regeneration is deterministic: same input source, byte-identical output) | n/a: no runtime limit; the generation budget is set by the builder, not the served surface | n/a: the tool surface is the boundary; upstream auth stays with the existing token handling | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R006.1` (a regeneration against new upstream documentation re-points the pinned source and re-proves the row) |
| `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R007` | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R007` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R007` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
