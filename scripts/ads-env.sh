#!/usr/bin/env bash
# source scripts/ads-env.sh

eval "$(/opt/homebrew/bin/brew shellenv)"
export PATH="$HOME/.local/bin:$PATH"

if [ -n "${ZSH_VERSION:-}" ]; then
  _SCRIPT_PATH="${(%):-%x}"
elif [ -n "${BASH_SOURCE[0]:-}" ]; then
  _SCRIPT_PATH="${BASH_SOURCE[0]}"
else
  _SCRIPT_PATH="$0"
fi
_ROOT="$(cd "$(dirname "$_SCRIPT_PATH")/.." && pwd)"
_ENV="$_ROOT/ads_manager/.env"

[ -f "$_ENV" ] || { echo "Missing $_ENV"; return 1 2>/dev/null || exit 1; }

while IFS= read -r line || [ -n "$line" ]; do
  case "$line" in ''|\#*) continue ;; esac
  [[ "$line" == *=* ]] && export "$line"
done < "$_ENV"

export GOOGLE_ADS_LOGIN_CUSTOMER_ID="${GOOGLE_ADS_LOGIN_CUSTOMER_ID//-/}"
export GOOGLE_ADS_CUSTOMER_ID="${GOOGLE_ADS_CUSTOMER_ID//-/}"
export GOOGLE_ADS_MCP_TOOLS_CONFIG="$_ROOT/ads_manager/tools_config.yaml"

echo "Loaded ads_manager/.env (MCC=$GOOGLE_ADS_LOGIN_CUSTOMER_ID client=$GOOGLE_ADS_CUSTOMER_ID)"
