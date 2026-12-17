# CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.home.home-assistant-agent — home-assistant-agent

Owner: home-assistant-agent. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `home-assistant-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `home-assistant-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.

### User Story 2 - The pack extends only the core ontology (Priority: P1)

The fleet operator and the engine rely on this behaviour of ``: its pack adds terms under the core ontology and declares no second copy of a core term. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `` connector built from the default branch, **When** `tests/test_ontology_extends_core.py::test_pack_declares_no_core_term` runs, **Then** the served Turtle declares none of the listed core terms.

### Edge Cases

- If `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.

## Requirements

- **FR-001**: Default content. Rows: `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R001`.
- **FR-002**: The pack extends only the core ontology. Rows: `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R004`.
- **FR-003**: Home automation operator agent. Rows: `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R010`.
- **FR-004**: Home insights analyst agent. Rows: `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R011`.
- **FR-005**: Home platform administrator agent. Rows: `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R012`.
- **FR-006**: Home Assistant Home-Automation Specialist agent. Rows: `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R013`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R001`.
- **SC-002**: The served Turtle declares none of the listed core terms. Rows: `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R004`.
- **SC-003**: The prompt `home-assistant-home-automation-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R010`.
- **SC-004**: The prompt `home-assistant-home-insights-analyst` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R011`.
- **SC-005**: The prompt `home-assistant-home-platform-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R012`.
- **SC-006**: The prompt `home_automation_specialist` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R013`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R004` | plan.md Production caller chain | T-004 | tests/test_ontology_extends_core.py::test_pack_declares_no_core_term |
| FR-003 | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R010` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R011` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R012` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R013` | [plan.md](plan.md) | T-008 | [test-spec.md](test-spec.md) |

## Cross-connector use cases

The home-assistant-agent connector's served record classes join with the classes other fleet connectors serve through the identities below. Each competency question joins a class this connector serves with a declared core class the fleet's queries read.

### CQ-1 Which served area records do the fleet's place queries cover?

- Join keys: the served area identity to the place catalog it rolls up onto.
- OWL: :Area rdfs:subClassOf core:Place.
- SHACL: every served area resolves to its declared core:Place parent.
- UQL: SELECT ?x WHERE { ?x a home:Area }.

### CQ-2 Which served sensor reading records do the fleet's observation queries cover?

- Join keys: the served sensor reading identity to the observation catalog it rolls up onto.
- OWL: :SensorReading rdfs:subClassOf core:Observation.
- SHACL: every served sensor reading resolves to its declared core:Observation parent.
- UQL: SELECT ?x WHERE { ?x a home:SensorReading }.

### CQ-3 Which served home assistant service records do the fleet's action queries cover?

- Join keys: the served home assistant service identity to the action catalog it rolls up onto.
- OWL: :HomeAssistantService rdfs:subClassOf core:Action.
- SHACL: every served home assistant service resolves to its declared core:Action parent.
- UQL: SELECT ?x WHERE { ?x a home:HomeAssistantService }.

### CQ-4 Which served device records do the fleet's hardware-identity queries cover?

- Join keys: the device's hardware-address connection tuple, normalized by each contract it joins.
- OWL: infra:Device hasLinkKey :LinkKey; hasLinkKey is a sub-property of core:sameHost and core:sameDevice; :LinkKey rdfs:subClassOf core:Concept.
- SHACL: every served device with a hardware-address tuple has one hasLinkKey edge per joined contract; a device whose address is no key takes no edge.
- UQL: SELECT ?d ?k WHERE { ?d a infra:Device ; :hasLinkKey ?k }.

The join properties the ontology declares for this question:

- `:hasLinkKey` joins `infra:Device` onto the key class `:LinkKey`, a subclass of the declared core class `core:Concept`; the workload-inventory-link and robot-device-link contracts mint the key each device reaches.
