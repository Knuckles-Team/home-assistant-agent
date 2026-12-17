# CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R002 One typed tool per operation.
- [x] T003 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R003 Models accept the live server's shapes.
- [x] T004 [US2] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R004 The pack extends only the core ontology.
- [x] T005 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R005 Run on the scion-sdk the connector declares: bind the installed-version test.
- [ ] T006 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R006.1 Regenerate the client and the served surface from the pinned Home Assistant REST API documentation so the 8 unbound operations are served; bound test `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned).
- [ ] T007 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R007 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [x] T008 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008 Serve the device-registry read (connection tuples) as its own typed tool and bind the test.
- [x] T009 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R009 Declare the peer edges of the workload-inventory-link and robot-device-link contracts on the devices source and bind the test.
- [ ] T010 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R010 Home automation operator agent.
- [ ] T011 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R011 Home insights analyst agent.
- [ ] T012 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R012 Home platform administrator agent.
- [ ] T013 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R013 Home Assistant Home-Automation Specialist agent.
- [ ] T014 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R014 The connector declares what it provides to the core.
- [ ] T015 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R015 Every hand-written tool states its effect: read, write or destructive.
