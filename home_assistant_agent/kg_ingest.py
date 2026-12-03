"""Native medulla ingestion for Home Assistant records (typed graph nodes).

CONCEPT:AU-KG.ingest.enterprise-source-extractor. This is the record-source twin of
media-downloader's blob ingestion: the package natively pushes its home-automation data
into the medulla knowledge graph as **typed OWL nodes** (`:Device`, `:Entity`,
`:Area`, `:SensorReading`, `:HomeAssistantService`, `:LogbookEntry`) + links through the
canonical ``scion_sdk.ingest`` knowledge-ingest facade.

Two modalities, per the ``homeassistant`` ontology leg:

* **typed nodes** — entity registry + live states → :Entity/:Device/:Area nodes + links.
* **timeseries** — each state / history point → a :SensorReading node linked :readingOf
  its :Entity, carrying :state + :measuredAt (the sensor-reading timeseries).

Entirely best-effort and engine-guarded: with no reachable engine, every entry point
**no-ops** (returns ``None``), so the connector keeps working with zero KG infrastructure.
Nodes carry shared provenance via the ``IngestBinding`` and match the classes federated by
``home_assistant_agent.ontology``. Node ids follow ``homeassistant:<class>:<externalId>``.
"""

from __future__ import annotations

import hashlib
import logging
from pathlib import Path
from typing import Any

from scion_sdk.connector_identity import connector_name
from scion_sdk.ingest import (
    ContractSource,
    ChangeSet,
    Entity,
    IngestError,
    KnowledgeIngest,
    Relationship,
    current_ingest,
)

logger = logging.getLogger("home_assistant_agent.kg")

_SOURCE = connector_name("home_assistant_agent")
_DOMAIN = "homeassistant"
#: The local declaration the engine must have accepted: the connector's mappings.
_DECLARATION = Path(__file__).parent / "ontology" / "mappings" / "source.yaml"

#: The contract every binding of this connector runs under; its digest is the
#: SHA-256 of the shipped mapping declaration, so a changed declaration is
#: refused (``contract_not_accepted``) until the engine accepts the new one.
CONTRACT = ContractSource(digest=hashlib.sha256(_DECLARATION.read_bytes()).hexdigest())

_BINDING = CONTRACT.bind(_SOURCE, _DOMAIN)


def _to_entity(record: dict[str, Any]) -> Entity:
    return Entity(
        id=record["id"],
        node_type=record["node_type"],
        properties={k: v for k, v in record.items() if k not in ("id", "node_type")},
    )


def _to_relationship(record: dict[str, Any]) -> Relationship:
    props = {
        k: v for k, v in record.items() if k not in ("source", "target", "relationship")
    }
    return Relationship(
        source=record["source"],
        target=record["target"],
        relationship=record["relationship"],
        properties=props or None,
    )


async def ingest_entities(
    entities: list[dict[str, Any]],
    relationships: list[dict[str, Any]] | None = None,
    *,
    ingest: KnowledgeIngest | None = None,
) -> dict[str, int] | None:
    """Write canonical typed nodes and relationships through the knowledge-ingest facade.

    ``entities``: ``[{"id":..., "node_type":<owl:Class>, ...props}]``.
    ``relationships``: ``[{"source":id, "target":id, "relationship":<link>}]``.
    Returns ``{"nodes":n, "edges":m}`` or ``None`` (no engine / failure; never raises).
    ``ingest`` may be injected (tests); otherwise the installed process-global service
    is used.
    """
    entities = [e for e in (entities or []) if e.get("id")]
    if not entities:
        return None
    try:
        change_set = ChangeSet(
            entities=tuple(_to_entity(e) for e in entities),
            relationships=tuple(_to_relationship(r) for r in relationships or ()),
        )
        service = ingest or current_ingest()
        receipt = await service.submit(_BINDING, change_set)
        return {"nodes": receipt.affected_count, "edges": receipt.relationship_count}
    except (IngestError, Exception) as e:  # noqa: BLE001 — engine optional; best-effort
        logger.warning("KG ingest: knowledge ingest failed: %s", e)
        return None


def _as_dict(record: Any) -> dict[str, Any]:
    """Coerce a pydantic model / mapping into a plain dict."""
    if hasattr(record, "model_dump"):
        return record.model_dump()
    if isinstance(record, dict):
        return record
    return dict(record)


def _reading_id(entity_id: str, ts: str | None) -> str:
    """Stable id for a timeseries reading of an entity at a timestamp."""
    stamp = ts or "latest"
    return f"{_DOMAIN}:reading:{entity_id}@{stamp}"


async def ingest_states(
    states: list[Any],
    *,
    with_readings: bool = True,
    ingest: KnowledgeIngest | None = None,
) -> dict[str, int] | None:
    """Map Home Assistant states (``HAState``) → :Entity (+ :SensorReading) nodes.

    Each state contributes an :Entity node keyed ``homeassistant:entity:<entity_id>``
    carrying its friendly_name / unit_of_measurement / device_class (from attributes),
    and — when ``with_readings`` — a :SensorReading timeseries node ``:readingOf`` it,
    carrying the state value + last_updated timestamp.
    """
    entities: list[dict[str, Any]] = []
    relationships: list[dict[str, Any]] = []
    for raw in states or []:
        rec = _as_dict(raw)
        entity_id = rec.get("entity_id")
        if not entity_id:
            continue
        attrs = rec.get("attributes") or {}
        node_id = f"{_DOMAIN}:entity:{entity_id}"
        entities.append(
            {
                "id": node_id,
                "node_type": "Entity",
                "entityId": entity_id,
                "state": rec.get("state"),
                "friendlyName": attrs.get("friendly_name"),
                "unitOfMeasurement": attrs.get("unit_of_measurement"),
                "deviceClass": attrs.get("device_class"),
                "measuredAt": rec.get("last_updated") or rec.get("last_changed"),
                "externalToolId": entity_id,
            }
        )
        if with_readings:
            ts = rec.get("last_updated") or rec.get("last_changed")
            rid = _reading_id(entity_id, ts)
            entities.append(
                {
                    "id": rid,
                    "node_type": "SensorReading",
                    "entityId": entity_id,
                    "state": rec.get("state"),
                    "unitOfMeasurement": attrs.get("unit_of_measurement"),
                    "measuredAt": ts,
                }
            )
            relationships.append(
                {"source": rid, "target": node_id, "relationship": "readingOf"}
            )
    return await ingest_entities(entities, relationships, ingest=ingest)


async def ingest_registry(
    display: Any,
    *,
    ingest: KnowledgeIngest | None = None,
) -> dict[str, int] | None:
    """Map the entity registry (``HAEntityRegistryDisplay``) → :Entity/:Device/:Area.

    Each registry entry yields an :Entity node with its platform, plus :Device and
    :Area nodes and :onDevice / :inArea links resolved from the compact registry
    fields (``ei``/``pl``/``di``/``ai``).
    """
    rec = _as_dict(display)
    raw_entries = rec.get("entities") or []
    entities: list[dict[str, Any]] = []
    relationships: list[dict[str, Any]] = []
    seen_devices: set[str] = set()
    seen_areas: set[str] = set()
    for raw in raw_entries:
        entry = _as_dict(raw)
        entity_id = entry.get("ei")
        if not entity_id:
            continue
        ent_node = f"{_DOMAIN}:entity:{entity_id}"
        entities.append(
            {
                "id": ent_node,
                "node_type": "Entity",
                "entityId": entity_id,
                "platform": entry.get("pl"),
                "friendlyName": entry.get("en"),
                "externalToolId": entity_id,
            }
        )
        device_id = entry.get("di")
        if device_id:
            dev_node = f"{_DOMAIN}:device:{device_id}"
            if device_id not in seen_devices:
                entities.append(
                    {"id": dev_node, "node_type": "Device", "deviceId": device_id}
                )
                seen_devices.add(device_id)
            relationships.append(
                {"source": ent_node, "target": dev_node, "relationship": "onDevice"}
            )
        area_id = entry.get("ai")
        if area_id:
            area_node = f"{_DOMAIN}:area:{area_id}"
            if area_id not in seen_areas:
                entities.append(
                    {"id": area_node, "node_type": "Area", "areaId": area_id}
                )
                seen_areas.add(area_id)
            relationships.append(
                {"source": ent_node, "target": area_node, "relationship": "inArea"}
            )
    return await ingest_entities(entities, relationships, ingest=ingest)


async def ingest_history(
    entity_id: str,
    history: list[Any],
    *,
    ingest: KnowledgeIngest | None = None,
) -> dict[str, int] | None:
    """Map a Home Assistant history series → :SensorReading timeseries nodes.

    ``history`` is the flat list of ``HAState`` points for a single ``entity_id`` (the
    inner list from ``get_history``). Each point becomes a :SensorReading ``:readingOf``
    the entity, keyed by its timestamp so re-ingesting the same window is idempotent.
    """
    if not entity_id:
        return None
    ent_node = f"{_DOMAIN}:entity:{entity_id}"
    entities: list[dict[str, Any]] = [
        {"id": ent_node, "node_type": "Entity", "entityId": entity_id}
    ]
    relationships: list[dict[str, Any]] = []
    for raw in history or []:
        rec = _as_dict(raw)
        ts = rec.get("last_updated") or rec.get("last_changed")
        attrs = rec.get("attributes") or {}
        rid = _reading_id(entity_id, ts)
        entities.append(
            {
                "id": rid,
                "node_type": "SensorReading",
                "entityId": entity_id,
                "state": rec.get("state"),
                "unitOfMeasurement": attrs.get("unit_of_measurement"),
                "measuredAt": ts,
            }
        )
        relationships.append(
            {"source": rid, "target": ent_node, "relationship": "readingOf"}
        )
    return await ingest_entities(entities, relationships, ingest=ingest)
