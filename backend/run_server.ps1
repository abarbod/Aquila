# Run Aquila-X backend server
Set-Location $PSScriptRoot
python -m uvicorn app.main:app --reload

