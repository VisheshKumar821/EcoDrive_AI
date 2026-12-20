# Builds a Linux x86_64 AWS Lambda deployment zip on Windows (no Docker needed).
$ErrorActionPreference = "Stop"

$buildDir = "lambda_build"
$zipFile = "lambda_package.zip"

if (Test-Path $buildDir) { Remove-Item -Recurse -Force $buildDir }
if (Test-Path $zipFile) { Remove-Item -Force $zipFile }

Write-Host "1. Installing Linux Python 3.12 wheels..."
uv pip install `
    --target $buildDir `
    --python-platform x86_64-manylinux_2_28 `
    --python-version 3.12 `
    --only-binary :all: `
    -r requirements-lambda.txt
if ($LASTEXITCODE -ne 0) { throw "uv pip install failed" }

Write-Host "2. Copying app code and ML models..."
Copy-Item "api.py", "run_predictions.py" -Destination $buildDir
New-Item -ItemType Directory -Force -Path "$buildDir\simulatorfldr\ml\models" | Out-Null
Copy-Item "simulatorfldr\ml\inference.py" -Destination "$buildDir\simulatorfldr\ml\inference.py"
Copy-Item "simulatorfldr\ml\models\*" -Destination "$buildDir\simulatorfldr\ml\models\"

# Remove bytecode caches to keep the zip smaller
Get-ChildItem -Path $buildDir -Recurse -Directory -Filter "__pycache__" | Remove-Item -Recurse -Force

Write-Host "3. Zipping with POSIX paths..."
simulatorfldr\.venv\Scripts\python.exe -c "
import os, zipfile
src, out = '$buildDir', '$zipFile'
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
    for root, _, files in os.walk(src):
        for f in files:
            full = os.path.join(root, f)
            arc = os.path.relpath(full, src).replace(os.sep, '/')
            zf.write(full, arc)
print('Created', out, f'({os.path.getsize(out) / (1024*1024):.1f} MB)')
"

Remove-Item -Recurse -Force $buildDir
Write-Host "Done! Upload $zipFile to S3 (in ap-south-1) and select it in AWS Lambda."
