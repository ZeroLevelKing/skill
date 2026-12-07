param(
    [Parameter(Mandatory=$true)][ValidateSet('Pull','Push')][string]$Mode,
    [string[]]$Skill = @(),
    [string]$Message = 'Update personal skills'
)
$ErrorActionPreference = 'Stop'
$repo = Split-Path (Split-Path $PSScriptRoot -Parent) -Parent
$expectedRemote = 'git@github.com:ZeroLevelKing/skill.git'
$oldSsh = $env:GIT_SSH_COMMAND
$oldPrompt = $env:GIT_TERMINAL_PROMPT
function Run-Git([string[]]$GitArgs) {
    & git -C $repo @GitArgs
    if ($LASTEXITCODE -ne 0) { throw "git $($GitArgs -join ' ') failed (exit $LASTEXITCODE)" }
}
try {
    $env:GIT_TERMINAL_PROMPT = '0'
    $env:GIT_SSH_COMMAND = 'ssh -o BatchMode=yes -o ConnectTimeout=10 -o ConnectionAttempts=1'
    $remote = (Run-Git -GitArgs @('remote','get-url','origin') | Out-String).Trim()
    if ($remote -ne $expectedRemote) { throw "Unexpected origin: $remote" }
    $branch = (Run-Git -GitArgs @('symbolic-ref','--short','HEAD') | Out-String).Trim()
    if ($branch -ne 'main') { throw "Expected branch main, found $branch. No branch was changed." }
    if ($Mode -eq 'Pull') {
        Run-Git -GitArgs @('fetch','--prune','origin')
        $dirty = @(Run-Git -GitArgs @('status','--porcelain'))
        if ($dirty.Count -gt 0) {
            Write-Output 'Local changes exist; fetch succeeded, pull skipped to preserve edits.'
            Run-Git -GitArgs @('rev-list','--left-right','--count','HEAD...origin/main')
            exit 0
        }
        Run-Git -GitArgs @('pull','--ff-only','origin','main')
    } else {
        if ($Skill.Count -eq 0) { throw 'Push requires -Skill with the skill directories changed in this task.' }
        foreach ($name in $Skill) {
            if ($name -notmatch '^[a-z0-9][a-z0-9-]*$' -or -not (Test-Path -LiteralPath (Join-Path $repo "$name/SKILL.md"))) {
                throw "Invalid or missing skill directory: $name"
            }
        }
        $staged = @(Run-Git -GitArgs @('diff','--cached','--name-only'))
        foreach ($path in $staged) {
            if (($path -split '/')[0] -notin $Skill) { throw "Unrelated staged path: $path. Index preserved." }
        }
        Run-Git -GitArgs (@('add','-A','--') + $Skill)
        $changes = @(Run-Git -GitArgs @('diff','--cached','--name-only'))
        if ($changes.Count -gt 0) { Run-Git -GitArgs @('commit','-m',$Message) }
        Run-Git -GitArgs @('push','origin','HEAD:main')
        $local = (Run-Git -GitArgs @('rev-parse','HEAD') | Out-String).Trim()
        $remoteHead = (Run-Git -GitArgs @('ls-remote','origin','refs/heads/main') | Out-String).Trim().Split("`t")[0]
        if ($local -ne $remoteHead) { throw 'Push returned, but remote main does not match local HEAD.' }
        Write-Output "Remote main verified: $local"
    }
} catch {
    Write-Warning "Skill sync did not complete: $($_.Exception.Message)"
    exit 1
} finally {
    $env:GIT_SSH_COMMAND = $oldSsh
    $env:GIT_TERMINAL_PROMPT = $oldPrompt
}

