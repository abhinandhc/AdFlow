#!/usr/bin/env bash
# Source this file from the AdFlow repo root:
#   source scripts/ads-env.sh

eval "$(/opt/homebrew/bin/brew shellenv)"
export PATH="$HOME/.local/bin:$PATH"

_REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

export GOOGLE_CLOUD_PROJECT=adsflow-516713
export GOOGLE_APPLICATION_CREDENTIALS="$HOME/.config/gcloud/application_default_credentials.json"
export GOOGLE_ADS_LOGIN_CUSTOMER_ID=6627883719
export GOOGLE_ADS_MCP_TOOLS_CONFIG="$_REPO_ROOT/ads_manager/tools_config.yaml"

echo "Ads env loaded:"
echo "  GOOGLE_CLOUD_PROJECT=$GOOGLE_CLOUD_PROJECT"
echo "  GOOGLE_APPLICATION_CREDENTIALS=$GOOGLE_APPLICATION_CREDENTIALS"
echo "  GOOGLE_ADS_LOGIN_CUSTOMER_ID=$GOOGLE_ADS_LOGIN_CUSTOMER_ID"
echo "  GOOGLE_ADS_MCP_TOOLS_CONFIG=$GOOGLE_ADS_MCP_TOOLS_CONFIG"
