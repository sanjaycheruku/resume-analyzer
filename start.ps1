# ResumeAI — Quick Start
Write-Host "Starting ResumeAI at http://127.0.0.1:5000 ..." -ForegroundColor Cyan
Set-Location -Path "$PSScriptRoot\backend"
uv run app.py
