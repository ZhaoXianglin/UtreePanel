@echo off
REM 运行脚本 (Windows)

echo 启动 Utree Panel...

REM 检查虚拟环境
if exist ".venv\Scripts\activate.bat" (
    echo 激活虚拟环境...
    call .venv\Scripts\activate.bat
)

REM 添加 src 目录到 PYTHONPATH
set PYTHONPATH=%PYTHONPATH%;%CD%\src

cd src
python main.py
pause
