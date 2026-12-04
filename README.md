# AdFlow — Google Ads MCP Agent

Specialist agent that connects to a Google Ads Manager (MCC) test account via the official [google-ads-mcp](https://github.com/googleads/google-ads-mcp) server and pulls campaign data.

## Layout

```text
.
├── ads_manager/           # Google ADK agent (adk run / adk web)
│   ├── agent.py
│   ├── tools_config.yaml  # read-only MCP namespaces
│   └── .env.example
├── .gemini/
│   ├── settings.json      # Gemini CLI → google-ads-mcp
│   └── agents/ads-manager.md
└── scripts/ads-env.sh     # local env exports
```

## Prerequisites

- Google Cloud project with **Google Ads API** enabled (`adsflow-516713`)
- OAuth Desktop client + ADC with Ads scopes
- `pipx install --python /opt/homebrew/bin/python3.14 google-ads-mcp`
- Gemini CLI (`gemini`) and/or `google-adk`
- MCC customer ID in `GOOGLE_ADS_LOGIN_CUSTOMER_ID`

## Run with Gemini CLI (primary)

Inside Gemini:

- `/mcp` — confirm `google-ads-mcp` tools
- Ask: `List my accessible Google Ads customers`
- Ask: `Show enabled campaigns and last 7 days clicks and cost`

Or invoke the specialist subagent if your Gemini CLI build supports agents:

```text
Use the ads-manager agent to list campaigns
```

## Run with ADK

```zsh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp ads_manager/.env.example ads_manager/.env
# edit ads_manager/.env — set GOOGLE_API_KEY and Ads vars
source scripts/ads-env.sh
adk run ads_manager
# or: adk web
```

## Security

- Never commit `secrets/`, `.env`, or OAuth/ADC JSON (see `.gitignore`).
- MCP tools are locked to read-only namespaces in `ads_manager/tools_config.yaml`.
