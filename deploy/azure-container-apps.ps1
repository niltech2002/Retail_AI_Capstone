param(
    [Parameter(Mandatory = $true)] [string]$ResourceGroup,
    [Parameter(Mandatory = $true)] [string]$Location,
    [Parameter(Mandatory = $true)] [string]$AcrName,
    [Parameter(Mandatory = $true)] [string]$ContainerAppsEnv,
    [Parameter(Mandatory = $true)] [string]$BackendApp,
    [Parameter(Mandatory = $true)] [string]$FrontendApp,
    [string]$SubscriptionId = "",
    [string]$LlmProvider = "azure",
    [string]$AzureOpenAiEndpoint = "",
    [string]$AzureOpenAiApiVersion = "2024-12-01-preview",
    [string]$AzureChatDeployment = "gpt-5.6-sol",
    [string]$AzureEmbeddingDeployment = "text-embedding-3-large",
    [string]$MockAiEnabled = "false"
)

$ErrorActionPreference = "Stop"

function Write-Step([string]$message) {
    Write-Host "`n==> $message" -ForegroundColor Cyan
}

Write-Step "Checking Azure CLI"
az --version | Out-Null

if ($SubscriptionId -ne "") {
    Write-Step "Setting subscription"
    az account set --subscription $SubscriptionId
}

Write-Step "Checking Azure login"
az account show | Out-Null

if (-not $env:AZURE_OPENAI_API_KEY) {
    throw "Set AZURE_OPENAI_API_KEY in your terminal environment before running this script."
}

Write-Step "Creating resource group"
az group create --name $ResourceGroup --location $Location | Out-Null

Write-Step "Creating ACR"
az acr create --name $AcrName --resource-group $ResourceGroup --sku Basic | Out-Null
$acrLoginServer = az acr show --name $AcrName --query loginServer -o tsv

Write-Step "Building backend image in ACR"
az acr build --registry $AcrName --image retail-ai-backend:latest --file backend/Dockerfile .

Write-Step "Building frontend image in ACR"
az acr build --registry $AcrName --image retail-ai-frontend:latest --file Dockerfile .

Write-Step "Creating Container Apps environment"
az containerapp env create --name $ContainerAppsEnv --resource-group $ResourceGroup --location $Location | Out-Null

Write-Step "Creating backend container app"
az containerapp create `
  --name $BackendApp `
  --resource-group $ResourceGroup `
  --environment $ContainerAppsEnv `
  --image "$acrLoginServer/retail-ai-backend:latest" `
  --target-port 8000 `
  --ingress external `
  --registry-server $acrLoginServer | Out-Null

$backendFqdn = az containerapp show --name $BackendApp --resource-group $ResourceGroup --query properties.configuration.ingress.fqdn -o tsv
$backendUrl = "https://$backendFqdn"

Write-Step "Creating frontend container app"
az containerapp create `
  --name $FrontendApp `
  --resource-group $ResourceGroup `
  --environment $ContainerAppsEnv `
  --image "$acrLoginServer/retail-ai-frontend:latest" `
  --target-port 8501 `
  --ingress external `
  --registry-server $acrLoginServer `
  --env-vars RETAIL_AI_BACKEND_URL=$backendUrl | Out-Null

$frontendFqdn = az containerapp show --name $FrontendApp --resource-group $ResourceGroup --query properties.configuration.ingress.fqdn -o tsv
$frontendUrl = "https://$frontendFqdn"

$corsOrigins = "$frontendUrl,http://localhost:8501,http://127.0.0.1:8501"

Write-Step "Updating backend runtime environment variables"
az containerapp update `
  --name $BackendApp `
  --resource-group $ResourceGroup `
  --set-env-vars `
    "CORS_ORIGINS=$corsOrigins" `
    "MOCK_AI_ENABLED=$MockAiEnabled" `
    "LLM_PROVIDER=$LlmProvider" `
    "AZURE_OPENAI_ENDPOINT=$AzureOpenAiEndpoint" `
    "AZURE_OPENAI_API_KEY=$($env:AZURE_OPENAI_API_KEY)" `
    "AZURE_OPENAI_API_VERSION=$AzureOpenAiApiVersion" `
    "AZURE_OPENAI_CHAT_DEPLOYMENT=$AzureChatDeployment" `
    "AZURE_OPENAI_EMBEDDING_DEPLOYMENT=$AzureEmbeddingDeployment" | Out-Null

Write-Step "Deployment complete"
Write-Host "Frontend URL: $frontendUrl" -ForegroundColor Green
Write-Host "Backend URL:  $backendUrl" -ForegroundColor Green
