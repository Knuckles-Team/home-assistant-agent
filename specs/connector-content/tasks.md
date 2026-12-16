# CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R002 One typed tool per operation.
- [x] T003 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R003 Models accept the live server's shapes.
- [x] T004 [US2] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R004 The pack extends only the core ontology.
- [x] T005 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R005 Serve the scion-sdk 0.17 line: move the pin, relock, and bind the test.
- [ ] T006 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R006.1 Regenerate the client and the served surface from the pinned Home Assistant REST API documentation so the 8 unbound operations are served; bound test `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned).
- [ ] T007 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R007 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [x] T008 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008 Serve the device-registry read (connection tuples) as its own typed tool and bind the test.
- [x] T009 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R009 Declare the peer edges of the workload-inventory-link and robot-device-link contracts on the devices source and bind the test.
- [ ] T010 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R010 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T011 [US1] CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R011 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
