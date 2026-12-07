# StudyPal_GenAI

1. Check if it's installed at all:
Test-Path "$env:USERPROFILE\.local\bin\uv.exe"

2a. If False — install it:
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

2b. If True — add the folder to your PATH permanently:
[Environment]::SetEnvironmentVariable(
    "Path",
    [Environment]::GetEnvironmentVariable("Path", "User") + ";$env:USERPROFILE\.local\bin",
    "User"
    )

3. Close and reopen PowerShell, then verify:
uv --version

https://studypalgenai-18.streamlit.app/
