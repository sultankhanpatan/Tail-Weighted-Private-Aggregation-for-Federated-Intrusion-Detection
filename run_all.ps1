# Runs every revision experiment in order (configs\01_... to 06_...).
# Safe to stop and restart: finished runs are kept in results\<name>\runs.jsonl and skipped.
# Keeps the PC awake while it runs. Overall progress: logs\run_all.log; each experiment: logs\<name>.log
#
#   powershell -ExecutionPolicy Bypass -File F:\TWPA\TWPA_paper_package\run_all.ps1
#   (only some:)  ... -File run_all.ps1 -Only 03_matched_lr_noise,04_adaptive_poisoning

param([string[]]$Only = @())

$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$py = "C:\Program Files\Python311\python.exe"
$master = Join-Path $here "logs\run_all.log"

Add-Type -Namespace Win32 -Name Power -MemberDefinition @'
[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint esFlags);
'@
# ES_CONTINUOUS | ES_SYSTEM_REQUIRED : no sleep while this script runs (screen may still turn off)
[Win32.Power]::SetThreadExecutionState([uint32]"0x80000001") | Out-Null

function Log($m) { $l = "{0:yyyy-MM-dd HH:mm:ss}  {1}" -f (Get-Date), $m; Add-Content -Path $master -Value $l; Write-Host $l }

$configs = Get-ChildItem (Join-Path $here "configs") -Filter "0*.json" | Sort-Object Name
Log "run_all start ($($configs.Count) experiments)"
foreach ($c in $configs) {
    $name = $c.BaseName
    if ($Only.Count -gt 0 -and $Only -notcontains $name) { continue }
    Log "START $name"
    $t0 = Get-Date
    & $py -u (Join-Path $here "run_experiment.py") $c.FullName
    $rc = $LASTEXITCODE
    if ($rc -ne 0) {   # first torch import is sometimes blocked once by Windows App Control: retry once
        Log "  $name exit $rc, retrying once"
        & $py -u (Join-Path $here "run_experiment.py") $c.FullName
        $rc = $LASTEXITCODE
    }
    $h = [math]::Round(((Get-Date) - $t0).TotalHours, 2)
    Log "END   $name exit=$rc  hours=$h"
}
Log "run_all finished"
[Win32.Power]::SetThreadExecutionState([uint32]"0x80000000") | Out-Null
