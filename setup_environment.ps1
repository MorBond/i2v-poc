# PowerShell script to set up I2V-POC environment
# Run from C:\git\i2v-poc

Write-Host "Setting up I2V-POC Environment" -ForegroundColor Green

# Check if running as administrator
if (-NOT ([Security.Principal.WindowsPrincipal] [Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] "Administrator")) {
    Write-Host "Please run this script as Administrator" -ForegroundColor Red
    exit 1
}

# Create directory structure
Write-Host "Creating project directories..." -ForegroundColor Yellow
$directories = @("docs", "src", "models", "tests", "config", "scripts", "temp")
foreach ($dir in $directories) {
    if (!(Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir | Out-Null
        Write-Host "  Created $dir" -ForegroundColor Gray
    }
}

# Check Python installation
Write-Host "`nChecking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    if ($pythonVersion -match "3.10") {
        Write-Host "  Python 3.10 found: $pythonVersion" -ForegroundColor Green
    } else {
        Write-Host "  WARNING: Python 3.10.12 recommended, found: $pythonVersion" -ForegroundColor Yellow
    }
} catch {
    Write-Host "  ERROR: Python not found. Please install Python 3.10.12" -ForegroundColor Red
    Write-Host "  Download from: https://www.python.org/downloads/release/python-31012/" -ForegroundColor Cyan
    exit 1
}

# Check CUDA installation
Write-Host "`nChecking CUDA installation..." -ForegroundColor Yellow
try {
    $nvidiaSmi = nvidia-smi --version 2>&1
    if ($nvidiaSmi) {
        Write-Host "  NVIDIA driver found" -ForegroundColor Green
        nvidia-smi
    }
} catch {
    Write-Host "  WARNING: nvidia-smi not found. Please ensure CUDA 12.6 is installed" -ForegroundColor Yellow
}

# Create virtual environment
Write-Host "`nCreating Python virtual environment..." -ForegroundColor Yellow
if (!(Test-Path "venv")) {
    python -m venv venv
    Write-Host "  Virtual environment created" -ForegroundColor Green
} else {
    Write-Host "  Virtual environment already exists" -ForegroundColor Gray
}

# Create activation reminder
Write-Host "`nTo continue setup, run:" -ForegroundColor Cyan
Write-Host "  .\venv\Scripts\Activate.ps1" -ForegroundColor White
Write-Host "  python scripts\install_dependencies.py" -ForegroundColor White

# Create .gitignore if not exists
if (!(Test-Path ".gitignore")) {
    $gitignore = @"
# Python
venv/
__pycache__/
*.pyc
*.pyo
*.pyd
.Python

# Models (large files)
models/
*.pth
*.safetensors
*.bin

# Temporary files
temp/
*.mp4
*.png
*.jpg

# IDE
.vscode/
.idea/
*.swp

# Environment
.env
*.log

# OS
.DS_Store
Thumbs.db
"@

    Set-Content -Path ".gitignore" -Value $gitignore
    Write-Host "`n.gitignore created" -ForegroundColor Green
}

Write-Host "`nSetup script completed!" -ForegroundColor Green