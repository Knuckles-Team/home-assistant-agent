"""CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R009: the device source joins every hardware address to the two shared device keys."""

from __future__ import annotations

import asyncio
from types import SimpleNamespace
from typing import Any
from unittest.mock import MagicMock

import pytest
from scion_sdk.ingest import ContractSource
from scion_sdk.ingest.live_declaration import load_declaration
from scion_sdk.ingest.source_sync import SourceCheckpointState, SourceSyncRunner
from scion_sdk.links import (
    declaration_problem,
    get_contract,
    key_node_id,
    normalize_key,
)

from home_assistant_agent.api.api_client_websocket import Api

pytestmark = pytest.mark.spec("CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R009")

INVENTORY_CONTRACT = "workload-inventory-link"
ROBOT_CONTRACT = "robot-device-link"
# The recorded hardware address and the key both contracts mint from it.
MAC = "aa:bb:cc:dd:ee:ff"
KEY = "device:aabbccddeeff"
PLUG_ID = "f47ac10b58cc4372a5670e02b2c3d479"
PLUG_ALT_ID = "3fa85f6457174562b3a456789abcde01"
RADIO_ID = "9bc26324b6774162b3a456789abcde02"
ZERO_ID = "1a2b3c4d5e6f708192a3b4c5d6e7f809"
SPARSE_ID = "7d8e9f0a1b2c3d4e5f60718293a4b5c6"


def _wire_device(
    device_id: str, name: str, connections: list[list[str]]
) -> dict[str, Any]:
    """A device entry in the recorded upstream wire shape (DeviceEntry.dict_repr).

    Recorded from the device registry's dictionary representation: the
    connections are ``[connection_type, value]`` pairs, the identifiers are
    ``[domain, key]`` pairs, the device id is a random UUID hex and the config
    entry id a ULID. Values here are representative; the shapes are the
    recorded ones.
    """
    return {
        "area_id": "living_room",
        "configuration_url": None,
        "config_entries": ["01AN4Z07BY79KA1307SR9X4MV3"],
        "config_entries_subentries": {},
        "config_entry_id": "01AN4Z07BY79KA1307SR9X4MV3",
        "config_subentry_id": None,
        "connections": connections,
        "created_at": 1763078400.0,
        "disabled_by": None,
        "entry_type": None,
        "hw_version": None,
        "id": device_id,
        "identifiers": [["mobile_app", device_id]],
        "labels": [],
        "manufacturer": "Acme Home",
        "model": "Smart Plug",
        "model_id": None,
        "modified_at": 1763078400.0,
        "name_by_user": None,
        "name": name,
        "next_name_part": None,
        "parent_device_id": None,
        "primary_config_entry": "01AN4Z07BY79KA1307SR9X4MV3",
        "serial_number": None,
        "sw_version": "1.12.3",
        "via_device_id": None,
    }


def _plug(device_id: str = PLUG_ID, mac: str = MAC) -> dict[str, Any]:
    return _wire_device(device_id, "Living Room Plug", [["mac", mac]])


class _Session:
    def __init__(self, entries: list[dict[str, Any]]) -> None:
        api = object.__new__(Api)
        api.headers = {"Authorization": "Bearer test-token"}
        api._ws_call = MagicMock(side_effect=lambda message: entries)
        self._api = api

    async def call_tool(self, name: str, arguments: Any) -> Any:
        assert name == "home_assistant_list_devices"
        # The MCP boundary delivers the served records as JSON.
        return [device.model_dump(mode="json") for device in self._api.list_devices()]

    async def tool_is_read_only(self, name: str) -> bool:
        return True


class _Ingest:
    def __init__(self) -> None:
        self.changes: list[Any] = []

    async def submit(self, binding: Any, changes: Any) -> Any:
        self.changes.append(changes)
        return SimpleNamespace(batch_digest="d" * 64)


class _Checkpoints:
    async def load(self, connector: str, source_id: str) -> Any:
        return SourceCheckpointState(connector=connector, source_id=source_id), 0

    async def store(self, state: Any, version: int) -> int:
        return version + 1


def _spec() -> Any:
    declaration = load_declaration("home_assistant_agent")
    return next(
        s for s in declaration.sources if s.source_id == "homeassistant-devices"
    )


def _sync(entries: list[dict[str, Any]]) -> tuple[Any, _Ingest]:
    ingest = _Ingest()
    runner = SourceSyncRunner(
        connector="home-assistant-mcp",
        server="home-assistant-mcp",
        session=_Session(entries),
        ingest=ingest,
        checkpoints=_Checkpoints(),
        contract=ContractSource(digest="0" * 64),
    )
    report = asyncio.run(runner.sync(_spec(), mode="full"))
    return report, ingest


def test_the_declared_edges_name_the_contracts_and_the_peer_role() -> None:
    spec = _spec()
    assert spec.record_type == "Device"
    assert [(edge.contract, edge.role, edge.relationship) for edge in spec.edges] == [
        (INVENTORY_CONTRACT, "peer", "hasLinkKey"),
        (ROBOT_CONTRACT, "peer", "hasLinkKey"),
    ]
    assert all(
        edge.target_field == "connections[type=mac].value" for edge in spec.edges
    )
    for contract in (INVENTORY_CONTRACT, ROBOT_CONTRACT):
        assert declaration_problem(contract, "peer", spec.record_type) is None


def test_a_device_with_a_hardware_address_carries_both_key_edges() -> None:
    report, ingest = _sync([_plug()])
    inventory = get_contract(INVENTORY_CONTRACT)
    robot = get_contract(ROBOT_CONTRACT)
    assert normalize_key(inventory, MAC) == KEY
    assert normalize_key(robot, MAC) == KEY

    (changes,) = ingest.changes
    assert [(r.source.id, r.target, r.relationship) for r in changes.relationships] == [
        (PLUG_ID, key_node_id(inventory, KEY), "hasLinkKey"),
        (PLUG_ID, key_node_id(robot, KEY), "hasLinkKey"),
    ]
    key_nodes = {e.id: e for e in changes.entities if e.node_type == "LinkKey"}
    assert key_nodes[key_node_id(inventory, KEY)].properties == {
        "contract": INVENTORY_CONTRACT,
        "key": KEY,
    }
    assert key_nodes[key_node_id(robot, KEY)].properties == {
        "contract": ROBOT_CONTRACT,
        "key": KEY,
    }
    devices = {e.id: e for e in changes.entities if e.node_type == "Device"}
    assert devices[PLUG_ID].properties["name"] == "Living Room Plug"
    assert report.link_refusals == 0


def test_the_same_hardware_address_in_another_form_reaches_the_same_keys() -> None:
    report, ingest = _sync([_plug(), _plug(PLUG_ALT_ID, "aa-bb-cc-dd-ee-ff")])
    (changes,) = ingest.changes
    assert len(changes.relationships) == 4
    # Two devices, one key node per contract: the form folding is the contract's.
    assert len({r.target for r in changes.relationships}) == 2
    assert report.link_refusals == 0


def test_a_device_without_a_hardware_address_takes_no_key() -> None:
    radio = _wire_device(
        RADIO_ID, "Hallway Motion Sensor", [["zigbee", "00:15:8d:00:01:23:45:67"]]
    )
    sparse = {"id": SPARSE_ID, "name": "Old Bridge Camera", "connections": []}
    report, ingest = _sync([radio, sparse])
    (changes,) = ingest.changes
    assert changes.relationships == ()
    assert report.link_refusals == 0
    assert report.submitted == 2


def test_an_unusable_hardware_address_is_refused_for_those_edges_only() -> None:
    report, ingest = _sync([_plug(), _plug(ZERO_ID, "00:00:00:00:00:00")])
    assert report.state == "completed"
    # One refusal per contract edge of the device whose address is no key.
    assert report.link_refusals == 2
    assert [s.record_id for s in report.link_refusal_samples] == [ZERO_ID, ZERO_ID]
    assert all(s.code == "LINK_KEY_INVALID" for s in report.link_refusal_samples)
    (changes,) = ingest.changes
    assert {r.source.id for r in changes.relationships} == {PLUG_ID}
    assert {e.id for e in changes.entities if e.node_type == "Device"} == {
        PLUG_ID,
        ZERO_ID,
    }


def test_the_served_resource_carries_the_contract_edges() -> None:
    import json

    from fastmcp import Client
    from scion_sdk.connector import build_server

    _, mcp = build_server("home_assistant_agent", command_args=[])

    async def read() -> Any:
        async with Client(mcp) as client:
            return json.loads(
                (await client.read_resource("connector://resources"))[0].text
            )

    served = asyncio.run(read())
    source = next(
        s for s in served["sources"] if s["source_id"] == "homeassistant-devices"
    )
    assert [(e["contract"], e["role"], e["relationship"]) for e in source["edges"]] == [
        (INVENTORY_CONTRACT, "peer", "hasLinkKey"),
        (ROBOT_CONTRACT, "peer", "hasLinkKey"),
    ]
    assert all(
        e["target_field"] == "connections[type=mac].value" for e in source["edges"]
    )
