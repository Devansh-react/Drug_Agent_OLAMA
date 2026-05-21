@echo off
REM Activate .venv and run Streamlit UI
IF NOT EXIST "%~dp0\.venv" (
    echo Virtual environment .venv not found. Run setup_venv.bat first.
    exit /b 1
)
call "%~dp0\.venv\Scripts\activate.bat"
streamlit run backend/frontend/streamlit_app.py --server.port=8501
