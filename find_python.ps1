$pythonPaths = @(
    "C:\Python*\python.exe",
    "C:\Users\$env:USERNAME\AppData\Local\Programs\Python\Python*\python.exe",
    "C:\Program Files\Python*\python.exe",
    "C:\Program Files (x86)\Python*\python.exe"
)

$pythonExe = $null
foreach ($path in $pythonPaths) {
    $found = Get-Item $path -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($found) {
        $pythonExe = $found.FullName
        break
    }
}

if ($pythonExe) {
    $pythonDir = Split-Path $pythonExe -Parent
    $env:Path = "$pythonDir;$pythonDir\Scripts;$env:Path"
    Write-Host "Found Python at: $pythonExe"
    python main_system.py
} else {
    Write-Host "Python not found. Please install from https://www.python.org/downloads/"
    Write-Host "Make sure to check 'Add Python to PATH' during installation"
    pause
}
