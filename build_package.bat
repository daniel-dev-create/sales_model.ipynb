@echo off
REM Build script for election-predictor package
REM This script builds the .whl file (like APK for Python)

echo ================================================
echo   ELECTION PREDICTOR - PACKAGE BUILD SCRIPT
echo ================================================
echo.

cd election_model_package

echo [1/4] Installing build tools...
pip install build twine wheel setuptools --quiet
if errorlevel 1 goto error

echo [2/4] Creating distribution package...
python -m build
if errorlevel 1 goto error

echo.
echo ================================================
echo PACKAGE BUILD COMPLETE!
echo ================================================
echo.
echo Generated files:
echo   - dist/election_predictor-1.0.0-py3-none-any.whl
echo   - dist/election_predictor-1.0.0.tar.gz
echo.
echo To install locally:
echo   pip install dist/election_predictor-1.0.0-py3-none-any.whl
echo.
echo To upload to PyPI:
echo   twine upload dist/*
echo.
goto end

:error
echo.
echo ERROR during build process!
echo Please check the error messages above.
pause
exit /b 1

:end
cd ..
pause
