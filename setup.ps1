# Setup script for Windows (PowerShell)

Write-Host "Checking for Python installation..."

if (!(Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "Python not found. Installing Python via winget..."
    winget install Python.Python.3 --accept-source-agreements --accept-package-agreements
    # Refresh environment variables
    $env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")
}

Write-Host "Setting up virtual environment..."

python -m venv venv

Write-Host "Virtual environment created in 'venv' folder."
Write-Host "To activate: venv\Scripts\activate"
Write-Host "To deactivate: deactivate"
