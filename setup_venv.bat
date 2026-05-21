@echo off
REM Creates a .venv virtual environment and installs requirements from req.txt
IF NOT EXIST "%~dp0\.venv" (
    echo Creating virtual environment in .venv
    python -m venv "%~dp0\.venv"
) ELSE (
    echo Virtual environment already exists at .venv
)

echo Activating virtual environment and installing dependencies
call "%~dp0\.venv\Scripts\activate.bat"
python -m pip install --upgrade pip
python -m pip install -r "%~dp0\req.txt"

echo Done. To activate manually in future, run:
echo    .venv\Scripts\activate.bat
