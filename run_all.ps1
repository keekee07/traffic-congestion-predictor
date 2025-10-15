# PowerShell convenience script to set up and run the demo locally.
# Open PowerShell in the project folder and run:
# .\run_all.ps1

if (-not (Test-Path -Path .venv)) {
    python -m venv .venv
    Write-Host 'Created venv in .venv'
}
Write-Host 'Activate venv:'
Write-Host '.\.venv\Scripts\Activate.ps1'
Write-Host 'Then run: pip install -r requirements.txt'
Write-Host ''
Write-Host 'After that run:'
Write-Host 'python train.py'
Write-Host 'uvicorn api:app --reload --port 8000'
Write-Host 'In another terminal: python producer.py --rate 1'
