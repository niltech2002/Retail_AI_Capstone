#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 6 ]]; then
  echo "Usage: $0 <resource-group> <location> <acr-name> <container-apps-env> <backend-app> <frontend-app> [subscription-id]"
  exit 1
fi

RG="$1"
LOC="$2"
ACR="$3"
ENV_NAME="$4"
BE_APP="$5"
FE_APP="$6"
SUB_ID="${7:-}"

LLM_PROVIDER="${LLM_PROVIDER:-azure}"
AZURE_OPENAI_ENDPOINT="${AZURE_OPENAI_ENDPOINT:-}"
AZURE_OPENAI_API_VERSION="${AZURE_OPENAI_API_VERSION:-2024-12-01-preview}"
AZURE_OPENAI_CHAT_DEPLOYMENT="${AZURE_OPENAI_CHAT_DEPLOYMENT:-gpt-5.6-sol}"
AZURE_OPENAI_EMBEDDING_DEPLOYMENT="${AZURE_OPENAI_EMBEDDING_DEPLOYMENT:-text-embedding-3-large}"
MOCK_AI_ENABLED="${MOCK_AI_ENABLED:-false}"

if [[ -z "${AZURE_OPENAI_API_KEY:-}" ]]; then
  echo "Set AZURE_OPENAI_API_KEY before running this script."
  exit 1
fi

echo "==> Checking Azure CLI"
az --version >/dev/null

if [[ -n "$SUB_ID" ]]; then
  echo "==> Setting subscription"
  az account set --subscription "$SUB_ID"
fi

echo "==> Checking Azure login"
az account show >/dev/null

echo "==> Creating resource group"
az group create --name "$RG" --location "$LOC" >/dev/null

echo "==> Creating ACR"
az acr create --name "$ACR" --resource-group "$RG" --sku Basic >/dev/null
ACR_LOGIN_SERVER=$(az acr show --name "$ACR" --query loginServer -o tsv)

echo "==> Building backend image"
az acr build --registry "$ACR" --image retail-ai-backend:latest --file backend/Dockerfile .

echo "==> Building frontend image"
az acr build --registry "$ACR" --image retail-ai-frontend:latest --file Dockerfile .

echo "==> Creating Container Apps environment"
az containerapp env create --name "$ENV_NAME" --resource-group "$RG" --location "$LOC" >/dev/null

echo "==> Creating backend app"
az containerapp create \
  --name "$BE_APP" \
  --resource-group "$RG" \
  --environment "$ENV_NAME" \
  --image "$ACR_LOGIN_SERVER/retail-ai-backend:latest" \
  --target-port 8000 \
  --ingress external \
  --registry-server "$ACR_LOGIN_SERVER" >/dev/null

BE_FQDN=$(az containerapp show --name "$BE_APP" --resource-group "$RG" --query properties.configuration.ingress.fqdn -o tsv)
BE_URL="https://${BE_FQDN}"

echo "==> Creating frontend app"
az containerapp create \
  --name "$FE_APP" \
  --resource-group "$RG" \
  --environment "$ENV_NAME" \
  --image "$ACR_LOGIN_SERVER/retail-ai-frontend:latest" \
  --target-port 8501 \
  --ingress external \
  --registry-server "$ACR_LOGIN_SERVER" \
  --env-vars RETAIL_AI_BACKEND_URL="$BE_URL" >/dev/null

FE_FQDN=$(az containerapp show --name "$FE_APP" --resource-group "$RG" --query properties.configuration.ingress.fqdn -o tsv)
FE_URL="https://${FE_FQDN}"
CORS_ORIGINS="$FE_URL,http://localhost:8501,http://127.0.0.1:8501"

echo "==> Updating backend env vars"
az containerapp update \
  --name "$BE_APP" \
  --resource-group "$RG" \
  --set-env-vars \
    CORS_ORIGINS="$CORS_ORIGINS" \
    MOCK_AI_ENABLED="$MOCK_AI_ENABLED" \
    LLM_PROVIDER="$LLM_PROVIDER" \
    AZURE_OPENAI_ENDPOINT="$AZURE_OPENAI_ENDPOINT" \
    AZURE_OPENAI_API_KEY="$AZURE_OPENAI_API_KEY" \
    AZURE_OPENAI_API_VERSION="$AZURE_OPENAI_API_VERSION" \
    AZURE_OPENAI_CHAT_DEPLOYMENT="$AZURE_OPENAI_CHAT_DEPLOYMENT" \
    AZURE_OPENAI_EMBEDDING_DEPLOYMENT="$AZURE_OPENAI_EMBEDDING_DEPLOYMENT" >/dev/null

echo "==> Deployment complete"
echo "Frontend URL: $FE_URL"
echo "Backend URL:  $BE_URL"
