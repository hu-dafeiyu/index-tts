@echo off
setlocal
cd /d "%~dp0.."

echo ============================================
echo IndexTTS - Personal Local WebUI
echo Default address: http://127.0.0.1:7860
echo ============================================
echo.

if not exist ".venv\Scripts\python.exe" (
  echo [ERROR] Project environment not found.
  echo First install dependencies in this repository with uv.
  echo Recommended base install: uv sync --extra webui
  echo Do not use --all-extras on an older GTX 10-series GPU unless you need those extras.
  pause
  exit /b 1
)

echo [GPU] NVIDIA driver / GPU information:
where nvidia-smi >nul 2>nul
if %errorlevel%==0 (
  nvidia-smi
) else (
  echo nvidia-smi not found. GPU status will be checked by PyTorch at startup.
)
echo.
echo Starting local-only WebUI...
echo If CUDA / PyTorch reports an unsupported GPU architecture, check the legacy GPU guide:
echo docs\PERSONAL_LOCAL_LEGACY_GPU_ZH.md
echo.
call uv run webui.py --host 127.0.0.1
if errorlevel 1 (
  echo.
  echo [ERROR] IndexTTS failed to start. Review the error above and the compatibility guide.
  pause
)
endlocal
