<#
.SYNOPSIS
    Put an Ordnung contract into a project from Windows (DR-007).

.DESCRIPTION
    A thin wrapper around tools/install that passes --copy, so each skill link
    (.claude/skills by default) is a real copy of .agents/skills instead of a
    symlink. Creating a symlink on Windows needs Developer Mode or admin;
    copying does not. The skills then exist twice — .agents/skills is the
    canonical one, and the copy carries a .ordnung-copy marker saying so.

    Needs Python 3.10+ on PATH (the checker and the pre-commit hook need it
    anyway) and Git for Windows, which ships the sh that runs the hook.

.PARAMETER Target
    The project to install into. Created if it does not exist.

.PARAMETER Persona
    Which persona to install: iac, game-hosting, advisory, knowledge-base,
    contract-authoring.

.PARAMETER Link
    Extra skill-dir link targets. Default: .claude/skills.

.PARAMETER Force
    Overwrite an existing AGENTS.md instead of writing AGENTS.md.ordnung-new.

.EXAMPLE
    .\tools\install.ps1 C:\projects\myapp -Persona iac

    If the execution policy blocks the script (the default on a fresh Windows
    client), launch it explicitly:

    powershell -NoProfile -ExecutionPolicy Bypass -File .\tools\install.ps1 C:\projects\myapp -Persona iac
#>
param(
    [Parameter(Mandatory = $true, Position = 0)] [string] $Target,
    [Parameter(Mandatory = $true)] [string] $Persona,
    [string[]] $Link = @(),
    [switch] $Force
)

$ErrorActionPreference = "Stop"

$py = Get-Command py -ErrorAction SilentlyContinue
if (-not $py) { $py = Get-Command python -ErrorAction SilentlyContinue }
if (-not $py) {
    Write-Error "Python 3 is not on PATH (looked for 'py' and 'python'). Install Python 3, then rerun."
    exit 1
}

$cmd = @((Join-Path $PSScriptRoot "install"), $Target, "--persona", $Persona, "--copy")
foreach ($l in $Link) { $cmd += @("--link", $l) }
if ($Force) { $cmd += "--force" }

& $py.Source @cmd
exit $LASTEXITCODE
