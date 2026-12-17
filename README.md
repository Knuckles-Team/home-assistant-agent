# Home Assistant

[Pages](https://knuckles-team.github.io/home-assistant-agent/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=home-assistant-agent) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/home-assistant-agent)](https://pypi.org/project/home-assistant-agent/) [![License](https://img.shields.io/pypi/l/home-assistant-agent)](LICENSE) [![CI](https://github.com/Knuckles-Team/home-assistant-agent/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/home-assistant-agent/actions/workflows/connector.yml)

Read the state of your Home Assistant devices, history and logs, and control them by calling services, firing events and handling intents.

## What you can ask

- Which lights are on right now?
- What was the temperature in the living room over the last 24 hours?
- Turn off the kitchen lights and tell me which services Home Assistant offers for them.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Home Assistant tools")`. Arbora serves this connector as the fleet server `home-assistant-agent`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `home-assistant-agent`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install home-assistant-agent
HOME_ASSISTANT_URL=http://homeassistant.local:8123 HOME_ASSISTANT_TOKEN=<your-long-lived-token> home-assistant-agent --transport stdio
```

## Example

Returns the current state of every entity; nothing in Home Assistant changes.

```python
act(
    op="fleet.call",
    params={
        "server": "home-assistant-agent",
        "tool": "home_assistant_get_states",
        "arguments": {},
    },
)
```

## Tools by purpose

44 tools; 33 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Entity states | Read the state of one or all entities and the device and entity registry, or set and delete a state record. | `home_assistant_delete_state`, `home_assistant_update_state` |
| Control devices | Call a service such as turning a light on, hand a spoken-style intent to Home Assistant, and render a template. | `home_assistant_call_service`, `home_assistant_handle_intent`, `home_assistant_render_template` |
| Services and targets | List the services, and the services, conditions and triggers that fit a given target. | none |
| History and logs | Read the history of an entity, the logbook and the error log. | none |
| Calendars and cameras | List calendars, read their events and fetch a camera picture. | none |
| Events | List event types, fire an event and subscribe to events or triggers. | `home_assistant_fire_event` |
| Voice assistant exposure | See which entities are exposed to voice assistants and expose or hide them. | `home_assistant_expose_entities`, `home_assistant_expose_or_unexpose_entities` |
| Configuration and health | Check that Home Assistant is up, read its configuration, components and panels, and validate its configuration files. | `home_assistant_check_config` |
| Knowledge graph | Load entity states and entity history into the knowledge graph. | `home_ingest_history`, `home_ingest_states` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `HOME_ASSISTANT_URL` | yes | Base URL of your Home Assistant. |
| `HOME_ASSISTANT_TOKEN` | yes | A long-lived access token created in your Home Assistant profile. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
