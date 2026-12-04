param(
    [Parameter(Mandatory)]
    [ValidateSet('start', 'stop', 'status')]
    [string]$Action
)

$ErrorActionPreference = 'Stop'
$composeFile = Join-Path $PSScriptRoot 'compose.yaml'

switch ($Action) {
    'start'  { docker compose --file $composeFile up --build --wait }
    'stop'   { docker compose --file $composeFile stop }
    'status' { docker compose --file $composeFile ps --all }
}

exit $LASTEXITCODE
