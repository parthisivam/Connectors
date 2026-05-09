@echo off
REM Create and activate a venv using Python 3.11 when available
cd /d %~dp0\..
set VENV_DIR=.venv
echo Creating virtual environment in %CD%\%VENV_DIR%

REM Try py -3.11 first
py -3.11 -V >nul 2>&1
if %ERRORLEVEL%==0 (
  py -3.11 -m venv %VENV_DIR%
) else (
  echo Python 3.11 not found via py launcher, trying `python` on PATH
  python -V >nul 2>&1
  if %ERRORLEVEL%==0 (
    python -m venv %VENV_DIR%
  ) else (
    echo Could not find Python. Please install Python 3.11 and ensure 'py' or 'python' is on PATH.
    exit /b 1
  )
)

echo To activate the venv run:
echo    %VENV_DIR%\Scripts\activate
echo After activation, run:
echo    python -m pip install --upgrade pip
echo    pip install -r requirements.txt

exit /b 0
