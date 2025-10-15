
<#
.SYNOPSIS
  Setup and run the Traffic Congestion project locally (PowerShell).
.DESCRIPTION
  Creates venv, installs deps, trains model (if missing), starts API and Streamlit, and optionally starts Docker Compose for Kafka.
#>

param(
  [switch]$UseDockerCompose = $false
)

function Ensure-Venv {
  if (-not (Test-Path -Path .\.venv)) {
    python -m venv .venv
    Write-Host "Created virtual environment in .venv"
  }
  .\.venv\Scripts\Activate.ps1
  python -m pip install --upgrade pip
  pip install -r requirements.txt
}

function Ensure-Model {
  if (-not (Test-Path -Path .\model.pkl)) {
    Write-Host "No model.pkl found. Training model..."
    python train.py
  } else {
    Write-Host "Found model.pkl — skipping training."
  }
}

function Start-Api {
  Write-Host "Starting API (uvicorn) in background..."
  Start-Process -NoNewWindow -FilePath python -ArgumentList "api.py" -PassThru | Out-Null
  Start-Sleep -Seconds 2
}

function Start-Streamlit {
  Write-Host "Starting Streamlit..."
  Start-Process -NoNewWindow -FilePath streamlit -ArgumentList "run streamlit_app.py" -PassThru | Out-Null
}

function Start-DockerCompose {
  Write-Host "Starting docker compose (Kafka + Zookeeper + API + consumer)..."
  docker compose up --build -d
}

# Main
Ensure-Venv
Ensure-Model

if ($UseDockerCompose) {
  Start-DockerCompose
  Write-Host "Waiting for services to stabilize..."
  Start-Sleep -Seconds 10
  Write-Host "You can view services with 'docker compose ps'"
} else {
  Start-Api
  Start-Streamlit
}

Write-Host "Done. Use Ctrl+C in the terminal to stop services or use docker compose down if you used Docker."
