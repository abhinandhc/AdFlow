"""Google Ads manager specialist agent (ADK + google-ads-mcp)."""

from __future__ import annotations

import os
import shutil
from pathlib import Path

from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

_AGENT_DIR = Path(__file__).resolve().parent
_TOOLS_CONFIG = _AGENT_DIR / "tools_config.yaml"

load_dotenv(_AGENT_DIR / ".env", override=True)
os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "FALSE")

_local_bin = str(Path.home() / ".local/bin")
_path = os.environ.get("PATH", "")
if _local_bin not in _path.split(":"):
    _path = f"{_local_bin}:{_path}" if _path else _local_bin

_mcc = "".join(c for c in os.getenv("GOOGLE_ADS_LOGIN_CUSTOMER_ID", "") if c.isdigit())
_client = "".join(c for c in os.getenv("GOOGLE_ADS_CUSTOMER_ID", "") if c.isdigit())
if not _mcc or not _client:
    raise RuntimeError(
        "Set GOOGLE_ADS_LOGIN_CUSTOMER_ID (MCC) and GOOGLE_ADS_CUSTOMER_ID "
        "(test client) in ads_manager/.env"
    )

os.environ["GOOGLE_ADS_LOGIN_CUSTOMER_ID"] = _mcc
os.environ["GOOGLE_ADS_CUSTOMER_ID"] = _client

_mcp_env = {
    **os.environ,
    "PATH": _path,
    "GOOGLE_ADS_LOGIN_CUSTOMER_ID": _mcc,
    "GOOGLE_ADS_CUSTOMER_ID": _client,
    "GOOGLE_ADS_MCP_TOOLS_CONFIG": str(_TOOLS_CONFIG),
    "GOOGLE_APPLICATION_CREDENTIALS": os.getenv(
        "GOOGLE_APPLICATION_CREDENTIALS",
        str(Path.home() / ".config/gcloud/application_default_credentials.json"),
    ),
}

root_agent = Agent(
    model="gemini-3.6-flash",
    name="google_ads_manager_agent",
    description="Pull Google Ads campaign data via google-ads-mcp (read-only).",
    instruction=(
        "You list campaigns for AdFlow using google-ads-mcp search_search.\n\n"
        f"Always use customer_id=\"{_client}\" and login_customer_id=\"{_mcc}\".\n"
        "Do not query other customer IDs unless the user asks.\n\n"
        "Default campaign query:\n"
        f"- customer_id=\"{_client}\"\n"
        f"- login_customer_id=\"{_mcc}\"\n"
        "- resource=\"campaign\"\n"
        "- fields=[\"campaign.id\",\"campaign.name\",\"campaign.status\","
        "\"metrics.clicks\",\"metrics.impressions\",\"metrics.cost_micros\"]\n"
        "- conditions=[\"campaign.status = 'ENABLED'\"] unless asked otherwise\n\n"
        "Return a short table (name/id, status, clicks, impressions, cost). "
        "Convert cost_micros to currency. Never invent metrics. Read-only only."
    ),
    tools=[
        McpToolset(
            connection_params=StdioConnectionParams(
                server_params=StdioServerParameters(
                    command=shutil.which("google-ads-mcp", path=_path) or "google-ads-mcp",
                    args=[],
                    env=_mcp_env,
                ),
                timeout=120,
            ),
        )
    ],
)
