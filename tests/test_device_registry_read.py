"""CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008: the device registry read serves every device with its connection tuples."""

from __future__ import annotations

from typing import Any

import pytest

from home_assistant_agent.api.api_client_websocket import Api
from home_assistant_agent.home_assistant_models import HAConnection, HADevice

pytestmark = pytest.mark.spec("CONN-HOME-ASSISTANT-AGENT-CONNECTOR-CONTENT-R008")

# Recorded from the upstream device registry wire shape: the WebSocket command
# config/device_registry/list answers each stored device entry with its
# dictionary representation (homeassistant/helpers/device_registry.py,
# DeviceEntry.dict_repr): `connections` are [connection_type, value] pairs with
# lower-case colon-form MAC values, `identifiers` are [domain, key] pairs, the
# device id is a random UUID hex and the config entry id a ULID. Values here
# are representative; the shapes are the recorded ones.
DEVICE_REGISTRY_LIST_RESULT: list[dict[str, Any]] = [
    {
        "area_id": "living_room",
        "configuration_url": None,
        "config_entries": ["01AN4Z07BY79KA1307SR9X4MV3"],
        "config_entries_subentries": {},
        "config_entry_id": "01AN4Z07BY79KA1307SR9X4MV3",
        "config_subentry_id": None,
        "connections": [["mac", "aa:bb:cc:dd:ee:ff"]],
        "created_at": 1763078400.0,
        "disabled_by": None,
        "entry_type": None,
        "hw_version": "2.0",
        "id": "f47ac10b58cc4372a5670e02b2c3d479",
        "identifiers": [["mobile_app", "aa:bb:cc:dd:ee:ff"]],
        "labels": [],
        "manufacturer": "Acme Home",
        "model": "Smart Plug",
        "model_id": None,
        "modified_at": 1763078400.0,
        "name_by_user": None,
        "name": "Living Room Plug",
        "next_name_part": None,
        "parent_device_id": None,
        "primary_config_entry": "01AN4Z07BY79KA1307SR9X4MV3",
        "serial_number": None,
        "sw_version": "1.12.3",
        "via_device_id": None,
    },
    {
        "area_id": "hallway",
        "configuration_url": None,
        "config_entries": ["01AP2K9M4T8V6X5W3Y2Z1Q0R7S"],
        "config_entries_subentries": {},
        "config_entry_id": "01AP2K9M4T8V6X5W3Y2Z1Q0R7S",
        "config_subentry_id": None,
        "connections": [["zigbee", "00:15:8d:00:01:23:45:67"]],
        "created_at": 1763078400.0,
        "disabled_by": None,
        "entry_type": None,
        "hw_version": None,
        "id": "3fa85f6457174562b3a456789abcde01",
        "identifiers": [["zha", "00:15:8d:00:01:23:45:67"]],
        "labels": [],
        "manufacturer": "Acme Home",
        "model": "Motion Sensor",
        "model_id": None,
        "modified_at": 1763078400.0,
        "name_by_user": None,
        "name": "Hallway Motion Sensor",
        "next_name_part": None,
        "parent_device_id": None,
        "primary_config_entry": "01AP2K9M4T8V6X5W3Y2Z1Q0R7S",
        "serial_number": None,
        "sw_version": None,
        "via_device_id": None,
    },
    {
        "area_id": "garden",
        "configuration_url": None,
        "config_entries": ["01AQ3L0N5U9W7Y6X4Z3A2R1S8T"],
        "config_entries_subentries": {},
        "config_entry_id": "01AQ3L0N5U9W7Y6X4Z3A2R1S8T",
        "config_subentry_id": None,
        "connections": [
            ["bluetooth", "cc:dd:ee:ff:00:11:22"],
            ["mac", "11:22:33:44:55:66"],
        ],
        "created_at": 1763078400.0,
        "disabled_by": None,
        "entry_type": None,
        "hw_version": None,
        "id": "9bc26324b6774162b3a456789abcde02",
        "identifiers": [["homekit", "11:22:33:44:55:66"]],
        "labels": ["outdoor"],
        "manufacturer": "Acme Home",
        "model": "Irrigation Valve",
        "model_id": None,
        "modified_at": 1763078400.0,
        "name_by_user": None,
        "name": "Garden Valve",
        "next_name_part": None,
        "parent_device_id": None,
        "primary_config_entry": "01AQ3L0N5U9W7Y6X4Z3A2R1S8T",
        "serial_number": None,
        "sw_version": None,
        "via_device_id": None,
    },
    {
        "id": "1a2b3c4d5e6f708192a3b4c5d6e7f809",
        "name": "Old Bridge Camera",
        "connections": [],
    },
]


def _api(result: list[dict[str, Any]]) -> tuple[Api, list[dict[str, Any]]]:
    """A client whose transport answers with ``result`` and records the commands."""
    api = object.__new__(Api)
    api.headers = {"Authorization": "Bearer test-token"}
    sent: list[dict[str, Any]] = []

    def _ws_call(message: dict[str, Any]) -> Any:
        sent.append(message)
        return result

    api._ws_call = _ws_call
    return api, sent


def test_the_read_binds_the_upstream_device_registry_command() -> None:
    """The client sends exactly the upstream command, one call per read."""
    api, sent = _api(DEVICE_REGISTRY_LIST_RESULT)
    devices = api.list_devices()
    assert sent == [{"type": "config/device_registry/list"}]
    assert len(devices) == len(DEVICE_REGISTRY_LIST_RESULT)
    assert all(isinstance(device, HADevice) for device in devices)


def test_every_device_entry_parses_with_its_connection_tuples() -> None:
    """Each entry keeps its recorded connection tuples as typed entries."""
    api, _ = _api(DEVICE_REGISTRY_LIST_RESULT)
    by_id = {device.id: device for device in api.list_devices()}

    plug = by_id["f47ac10b58cc4372a5670e02b2c3d479"]
    assert plug.name == "Living Room Plug"
    assert plug.area_id == "living_room"
    assert plug.manufacturer == "Acme Home"
    assert plug.connections == [HAConnection(type="mac", value="aa:bb:cc:dd:ee:ff")]

    valve = by_id["9bc26324b6774162b3a456789abcde02"]
    assert [(c.type, c.value) for c in valve.connections] == [
        ("bluetooth", "cc:dd:ee:ff:00:11:22"),
        ("mac", "11:22:33:44:55:66"),
    ]
    assert valve.labels == ["outdoor"]


def test_a_device_without_a_mac_connection_keeps_its_other_tuples() -> None:
    """A radio-only device parses with the tuples it carries; none means none."""
    api, _ = _api(DEVICE_REGISTRY_LIST_RESULT)
    by_id = {device.id: device for device in api.list_devices()}

    sensor = by_id["3fa85f6457174562b3a456789abcde01"]
    assert [(c.type, c.value) for c in sensor.connections] == [
        ("zigbee", "00:15:8d:00:01:23:45:67")
    ]

    sparse = by_id["1a2b3c4d5e6f708192a3b4c5d6e7f809"]
    assert sparse.connections == []
    assert sparse.name == "Old Bridge Camera"


def test_a_sparse_entry_keeps_the_fields_it_carries() -> None:
    """An entry that carries only id, name and connections parses; the rest stays unset."""
    api, _ = _api([DEVICE_REGISTRY_LIST_RESULT[-1]])
    (device,) = api.list_devices()
    assert device.id == "1a2b3c4d5e6f708192a3b4c5d6e7f809"
    assert device.name == "Old Bridge Camera"
    assert device.area_id is None
    assert device.manufacturer is None
    assert device.config_entries == []
