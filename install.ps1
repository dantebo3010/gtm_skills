[CmdletBinding()]
param(
    [ValidateSet("antigravity", "claude", "codex", "cursor", "")]
    [string]$Tool = ""
)

$ErrorActionPreference = "Stop"
$RepoUrl = "https://github.com/phaneendra2429/gtm_skills.git"

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Error "git is required but not installed."
    exit 1
}

if (-not (Get-Command python -ErrorAction SilentlyContinue) -and -not (Get-Command python3 -ErrorAction SilentlyContinue)) {
    Write-Warning "Python 3 was not found in PATH. Some helper scripts require Python 3."
}

if ([string]::IsNullOrWhiteSpace($Tool)) {
    if (Test-Path (Join-Path $env:USERPROFILE ".gemini")) {
        $Tool = "antigravity"
    } elseif (Test-Path (Join-Path $env:USERPROFILE ".claude")) {
        $Tool = "claude"
    } elseif (Test-Path (Join-Path $env:USERPROFILE ".codex")) {
        $Tool = "codex"
    } elseif (Test-Path ".cursor") {
        $Tool = "cursor"
    } else {
        $Tool = "antigravity"
    }
}

$TempDir = Join-Path ([System.IO.Path]::GetTempPath()) ("gtm_skills_" + [System.Guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Force -Path $TempDir | Out-Null

try {
    Write-Host "Installing 0-to-1,000 GTM Agency for '$Tool'..."
    git clone --depth 1 --quiet $RepoUrl (Join-Path $TempDir "gtm_skills")
    $Src = Join-Path $TempDir "gtm_skills"

    switch ($Tool) {
        "antigravity" {
            $Target = Join-Path $env:USERPROFILE ".gemini\config\plugins\gtm-agency"
            if (Test-Path $Target) { Remove-Item -Recurse -Force $Target }
            New-Item -ItemType Directory -Force -Path (Split-Path $Target -Parent) | Out-Null
            Copy-Item -Recurse -Force $Src $Target
            $GitDir = Join-Path $Target ".git"
            if (Test-Path $GitDir) { Remove-Item -Recurse -Force $GitDir }
            Write-Host "Installed plugin to $Target"
        }
        "claude" {
            $SkillsDir = Join-Path $env:USERPROFILE ".claude\skills"
            $AgentsDir = Join-Path $env:USERPROFILE ".claude\agents"
            New-Item -ItemType Directory -Force -Path $SkillsDir, $AgentsDir | Out-Null
            Copy-Item -Recurse -Force (Join-Path $Src "skills\*") $SkillsDir
            Copy-Item -Force (Join-Path $Src "agents\*.md") $AgentsDir
            Write-Host "Installed skills to $SkillsDir and agents to $AgentsDir"
        }
        "codex" {
            $SkillsDir = Join-Path $env:USERPROFILE ".codex\skills"
            New-Item -ItemType Directory -Force -Path $SkillsDir | Out-Null
            Copy-Item -Recurse -Force (Join-Path $Src "skills\*") $SkillsDir
            Write-Host "Installed skills to $SkillsDir"
        }
        "cursor" {
            $SkillsDir = Join-Path (Get-Location) ".agents\skills"
            New-Item -ItemType Directory -Force -Path $SkillsDir | Out-Null
            Copy-Item -Recurse -Force (Join-Path $Src "skills\*") $SkillsDir
            Write-Host "Installed skills to $SkillsDir"
        }
    }

    Write-Host ""
    Write-Host "Done! Open your product folder and tell your AI agent:"
    Write-Host '  "Run a 0-to-1,000 GTM plan for my product. Start by interviewing me."'
}
finally {
    if (Test-Path $TempDir) { Remove-Item -Recurse -Force $TempDir }
}
