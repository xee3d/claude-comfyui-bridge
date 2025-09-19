@echo off
echo ================================
echo ComfyUI MCP Server Setup
echo ================================
echo.

:: Check Python
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed!
    echo Please install Python 3.7+: https://python.org
    pause
    exit /b 1
)
python --version
echo SUCCESS: Python found

:: Install packages
echo.
echo Installing required Python packages...
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Package installation failed
    pause
    exit /b 1
)
echo SUCCESS: Packages installed

:: Configuration guide
echo.
echo ================================
echo Claude Desktop Setup Guide
echo ================================
echo.
echo 1. Close Claude Desktop
echo 2. Press Windows + R and type: %%APPDATA%%\Claude\
echo 3. Open claude_desktop_config.json with notepad
echo    ^(create new file if it doesn't exist^)
echo.
echo 4. Copy and paste this configuration:
echo.
echo {
echo   "mcpServers": {
echo     "comfyui": {
echo       "command": "python",
echo       "args": [
echo         "%CD%\\mcp-server.py"
echo       ],
echo       "env": {
echo         "COMFYUI_HOST": "127.0.0.1",
echo         "COMFYUI_PORT": "8188"
echo       }
echo     }
echo   }
echo }
echo.
echo 5. Save file and restart Claude Desktop
echo.
echo Next steps:
echo 1. Start ComfyUI ^(port 8188^)
echo 2. Ask Claude: "Check ComfyUI status"
echo.
pause