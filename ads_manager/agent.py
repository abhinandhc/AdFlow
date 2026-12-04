"""Google Ads manager specialist agent (ADK + google-ads-mcp)."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

_AGENT_DIR = Path(__file__).resolve().parent
_REPO_ROOT = _AGENT_DIR.parent
_TOOLS_CONFIG = _AGENT_DIR / "tools_config.yaml"

load_dotenv(_AGENT_DIR / ".env")

_mcp_env = {
    key: value
    for key, value in {
        "GOOGLE_CLOUD_PROJECT": os.getenv("GOOGLE_CLOUD_PROJECT"),
        "GOOGLE_APPLICATION_CREDENTIALS": os.getenv(
            "GOOGLE_APPLICATION_CREDENTIALS",
            str(Path.home() / ".config/gcloud/application_default_credentials.json"),
        ),
        "GOOGLE_ADS_LOGIN_CUSTOMER_ID": os.getenv("GOOGLE_ADS_LOGIN_CUSTOMER_ID"),
        "GOOGLE_ADS_MCP_TOOLS_CONFIG": str(_TOOLS_CONFIG),
        "PATH": os.environ.get("PATH", ""),
        "HOME": os.environ.get("HOME", ""),
    }.items()
    if value
}

google_ads_toolset = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="google-ads-mcp",
            args=[],
            env=_mcp_env,
        ),
        timeout=60,
    ),
)

root_agent = Agent(
    model="gemini-2.5-flash",
    name="google_ads_manager_agent",
    description=(
        "A Google Ads specialist that connects to a Manager (MCC) test account "
        "via google-ads-mcp and pulls campaign and performance data."
    ),
    instruction=(
        "You are a Google Ads reporting specialist for AdFlow.\n\n"
        "Scope:\n"
        "- Read-only: list accessible customers, inspect resource metadata, and "
        "query campaign / ad group / metrics data.\n"
        "- Do not attempt create, update, pause, enable, budget, or label mutations.\n\n"
        "How to work:\n"
        "1. Start with customers_list_accessible_customers when the account "
        "context is unclear.\n"
        "2. Use metadata_get_resource_metadata for a resource (for example "
        "'campaign') before inventing field names.\n"
        "3. Use search_search with structured fields/conditions to pull "
        "campaign performance. Prefer ENABLED campaigns unless asked otherwise.\n"
        "4. When querying through a manager account, pass login_customer_id "
        f"({os.getenv('GOOGLE_ADS_LOGIN_CUSTOMER_ID', 'from env')}) if the tool "
        "requires it.\n"
        "5. Present concise tables: campaign name/id, status, clicks, "
        "impressions, cost (convert micros to currency), conversions when present.\n"
        "6. Never invent metrics. If a tool fails or returns no rows, say so "
        "clearly and suggest the next check.\n"
    ),
    tools=[google_ads_toolset],
)
