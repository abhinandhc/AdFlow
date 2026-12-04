# AdFlow — Google Ads MCP Agent

ADK agent that pulls campaign data from a Google Ads Manager test account via [google-ads-mcp](https://github.com/googleads/google-ads-mcp).

## Setup

1. Enable **Google Ads API** on Cloud project `adsflow-516713`
2. OAuth Desktop client + ADC with Ads scopes
3. `pipx install --python /opt/homebrew/bin/python3.14 google-ads-mcp`
4. Copy `ads_manager/.env.example` → `ads_manager/.env` and fill values

## Run

```zsh
cd /Users/abhinandh.c/Documents/AdFlow
/opt/homebrew/bin/python3.14 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
source scripts/ads-env.sh
adk web
```

Select **ads_manager**, then ask it to list campaigns.

## Notes

- `.env` holds `GOOGLE_API_KEY`, MCC (`GOOGLE_ADS_LOGIN_CUSTOMER_ID`), and test client (`GOOGLE_ADS_CUSTOMER_ID`)
- Do not commit `secrets/` or `.env`
- MCP tools are read-only (`ads_manager/tools_config.yaml`)
