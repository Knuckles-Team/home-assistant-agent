"""What Home Assistant provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Read the state of your Home Assistant devices, history and logs, and control them "
        "by calling services, firing events and handling intents."
    ),
    asks=(
        "Which lights are on right now?",
        "What was the temperature in the living room over the last 24 hours?",
        "Turn off the kitchen lights and tell me which services Home Assistant offers for them.",
    ),
    example=ProfileExample(
        tool="home_assistant_get_states",
        arguments={},
        text="Returns the current state of every entity; nothing in Home Assistant changes.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Entity states",
            can_do="Read the state of one or all entities and the device and entity registry, or set and delete a state record.",
            tools=(
                "home_assistant_get_state",
                "home_assistant_get_states",
                "home_assistant_list_states",
                "home_assistant_list_devices",
                "home_assistant_get_entity_registry_display",
                "home_assistant_get_entity_registry_list_for_display",
                "home_assistant_update_state",
                "home_assistant_delete_state",
            ),
        ),
        ProfilePurpose(
            purpose="Control devices",
            can_do="Call a service such as turning a light on, hand a spoken-style intent to Home Assistant, and render a template.",
            tools=(
                "home_assistant_call_service",
                "home_assistant_handle_intent",
                "home_assistant_render_template",
            ),
        ),
        ProfilePurpose(
            purpose="Services and targets",
            can_do="List the services, and the services, conditions and triggers that fit a given target.",
            tools=(
                "home_assistant_get_services",
                "home_assistant_list_services",
                "home_assistant_get_services_for_target",
                "home_assistant_get_conditions_for_target",
                "home_assistant_get_triggers_for_target",
                "home_assistant_extract_from_target",
            ),
        ),
        ProfilePurpose(
            purpose="History and logs",
            can_do="Read the history of an entity, the logbook and the error log.",
            tools=(
                "home_assistant_get_history",
                "home_assistant_get_logbook",
                "home_assistant_get_error_log",
            ),
        ),
        ProfilePurpose(
            purpose="Calendars and cameras",
            can_do="List calendars, read their events and fetch a camera picture.",
            tools=(
                "home_assistant_get_calendars",
                "home_assistant_list_calendars",
                "home_assistant_get_calendar_events",
                "home_assistant_get_camera_proxy",
            ),
        ),
        ProfilePurpose(
            purpose="Events",
            can_do="List event types, fire an event and subscribe to events or triggers.",
            tools=(
                "home_assistant_get_events",
                "home_assistant_list_events",
                "home_assistant_fire_event",
                "home_assistant_subscribe_events",
                "home_assistant_subscribe_trigger",
                "home_assistant_unsubscribe_events",
            ),
        ),
        ProfilePurpose(
            purpose="Voice assistant exposure",
            can_do="See which entities are exposed to voice assistants and expose or hide them.",
            tools=(
                "home_assistant_list_exposed_entities",
                "home_assistant_expose_entities",
                "home_assistant_expose_or_unexpose_entities",
            ),
        ),
        ProfilePurpose(
            purpose="Configuration and health",
            can_do="Check that Home Assistant is up, read its configuration, components and panels, and validate its configuration files.",
            tools=(
                "home_assistant_ping",
                "home_assistant_status",
                "home_assistant_config",
                "home_assistant_get_config",
                "home_assistant_components",
                "home_assistant_get_components",
                "home_assistant_get_panels",
                "home_assistant_check_config",
                "home_assistant_validate_config",
            ),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load entity states and entity history into the knowledge graph.",
            tools=("home_ingest_states", "home_ingest_history"),
        ),
    ),
    settings=(
        ProfileSetting(
            name="HOME_ASSISTANT_URL",
            required=True,
            meaning="Base URL of your Home Assistant.",
            example="http://homeassistant.local:8123",
        ),
        ProfileSetting(
            name="HOME_ASSISTANT_TOKEN",
            required=True,
            meaning="A long-lived access token created in your Home Assistant profile.",
            example="<your-long-lived-token>",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Home Assistant",
    profile=PROFILE,
    dashboard=DashboardCard(widget_type="home_assistant", name="Home Assistant", category="Infrastructure", icon="home", env_prefix="HOME_ASSISTANT"),
)
