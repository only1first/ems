# Check if Python is installed in common locations
$pythonLocations = @(
    "C:\Python*\python.exe",
    "${env:LOCALAPPDATA}\Programs\Python\Python*\python.exe",
    "${env:ProgramFiles}\Python*\python.exe",
    "${env:ProgramFiles(x86)}\Python*\python.exe"
)

$pythonPath = $null
foreach ($loc in $pythonLocations) {
    $found = Get-Item $loc -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($found) {
        $pythonPath = $found.FullName
        break
    }
}

if (-not $pythonPath) {
    Write-Host "Python not found. Installing Python..."
    
    # Download Python installer
    $installerUrl = "https://www.python.org/ftp/python/3.10.0/python-3.10.0-amd64.exe"
    $installerPath = "$env:TEMP\python_installer.exe"
    
    Invoke-WebRequest -Uri $installerUrl -OutFile $installerPath
    
    # Install Python with PATH option
    Write-Host "Installing Python (this may take a few minutes)..."
    Start-Process -FilePath $installerPath -ArgumentList "/quiet", "InstallAllUsers=1", "PrependPath=1" -Wait
    
    # Refresh environment variables
    $env:Path = [System.Environment]::GetEnvironmentVariable("Path", "Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path", "User")
    
    # Clean up
    Remove-Item $installerPath
    
    Write-Host "Python installation complete. Please restart your computer and run this script again."
    Read-Host "Press Enter to exit"
    exit
}

# Add Python to PATH for this session
$pythonDir = Split-Path $pythonPath -Parent
$env:Path = "$pythonDir;$pythonDir\Scripts;$env:Path"

Write-Host "Found Python at: $pythonPath"
Write-Host "Installing requirements..."

# Install requirements
& $pythonPath -m pip install -r requirements.txt

# Run the main system
Write-Host "Starting the AI system..."
& $pythonPath main_system.py
