$ErrorActionPreference = "Stop"
$script = Join-Path $PSScriptRoot "validate-framework.py"
python $script
if ($LASTEXITCODE -ne 0) { throw "AISEF validation failed" }
