#!/bin/bash
# 运行脚本 (macOS/Linux)

echo "启动 Utree Panel..."

# 检查虚拟环境
if [ -d ".venv" ]; then
    echo "激活虚拟环境..."
    source .venv/bin/activate
fi

# 添加 src 目录到 PYTHONPATH
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"

cd src
python3 main.py
