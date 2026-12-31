# Install earshot (sound effects and audio measuring for agents) into .venv-audio in this folder.
# Optional, Windows only. Run by the manager, or by an agent only after the manager says yes: it downloads and installs software.
# What and why: vault/roblox-docs/audio-tools-earshot-higgsfield.md
#
# Usage, from this folder:
#   powershell -ExecutionPolicy Bypass -File scripts/setup_audio.ps1            # making + measuring, about 500 MB
#   powershell -ExecutionPolicy Bypass -File scripts/setup_audio.ps1 -Listen    # also the listening models, about 3 GB more
#   powershell -ExecutionPolicy Bypass -File scripts/setup_audio.ps1 -Mcp       # also register the MCP server for Claude Code
param([switch]$Listen, [switch]$Mcp)

# Windows PowerShell 5.1 turns a native program's stderr into an error under 'Stop', so failures are
# checked by exit code instead.
$ErrorActionPreference = 'Continue'
function Assert-Ok($what) { if ($LASTEXITCODE -ne 0) { Write-Host "FAILED: $what (exit $LASTEXITCODE)"; exit 1 } }
$root = Split-Path -Parent $PSScriptRoot
$venv = Join-Path $root '.venv-audio'
$vpy = Join-Path $venv 'Scripts\python.exe'
$repo = 'git+https://github.com/Leonxlnx/earshot'

function Find-Python312 {
    $found = cmd /c 'py -3.12 -c "import sys; print(sys.executable)" 2>nul'
    if ($LASTEXITCODE -eq 0 -and $found) { return ([string]$found).Trim() }
    foreach ($c in @("$env:LOCALAPPDATA\Programs\Python\Python312\python.exe", "$env:ProgramFiles\Python312\python.exe")) {
        if (Test-Path $c) { return $c }
    }
    return $null
}

# 1. Python 3.10 or newer (earshot needs it)
$python = Find-Python312
if (-not $python) {
    Write-Host 'Installing Python 3.12 with winget...'
    winget install --id Python.Python.3.12 -e --accept-source-agreements --accept-package-agreements
    $python = Find-Python312
    if (-not $python) { Write-Host 'Python 3.12 was installed but is not found yet. Open a new terminal and run this script again.'; exit 1 }
}
Write-Host "Python: $python"

# 2. ffmpeg (needed to write .ogg and .mp3)
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    Write-Host 'Installing ffmpeg with winget...'
    winget install --id Gyan.FFmpeg -e --accept-source-agreements --accept-package-agreements
    Write-Host 'ffmpeg is on PATH in NEW terminals only. Until then earshot writes .wav and .flac.'
}

# 3. The virtual environment and earshot
if (-not (Test-Path $vpy)) { & $python -m venv $venv; Assert-Ok 'creating .venv-audio' }
& $vpy -m pip install --upgrade pip
$extras = 'mcp,measure'
if ($Listen) {
    # the CPU build of torch is much smaller than the default one
    & $vpy -m pip install torch --index-url https://download.pytorch.org/whl/cpu
    $extras = 'mcp,measure,listen'
}
& $vpy -m pip install "earshot[$extras] @ $repo"
Assert-Ok 'pip install earshot (is git installed and on PATH?)'

if ($Listen) {
    Write-Host 'Downloading the two listening models (about 1.1 GB)...'
    & $vpy -m earshot doctor --fetch
}

# 4. A first sound, so the one-time compile happens now and the install is proven
$test = Join-Path $root 'vault\work\earshot-test'
New-Item -ItemType Directory -Force $test | Out-Null
& $vpy -m earshot make 'a soft success sound' -o (Join-Path $test 'success.wav')
Assert-Ok 'the first test sound'
& $vpy -m earshot doctor

if ($Mcp) {
    claude mcp add earshot --scope user -e EARSHOT_THREADS=3 -- $vpy -m earshot mcp
    Write-Host 'MCP server registered. Its tools load in sessions started after this.'
}

Write-Host ''
Write-Host "Done. Use it as:  $vpy -m earshot make ""a footstep on gravel"" -o step.wav"
Write-Host "Test sound: $test\success.wav  (play it: this is the first thing to listen to)"
