#!/bin/bash
# 钱包追踪系统启动脚本

echo "🚀 启动钱包追踪系统..."
echo ""

# 检查依赖
echo "📦 检查依赖..."
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到 python3"
    exit 1
fi

# 检查是否已安装依赖
if ! python3 -c "import flask" 2>/dev/null; then
    echo "⚠️  未检测到Flask，正在安装依赖..."
    pip3 install -r requirements.txt
fi

# 启动服务
echo "✅ 启动服务..."
echo "📍 访问地址: http://localhost:8080"
echo "📱 手机访问: http://$(ipconfig getifaddr en0 2>/dev/null || echo 'YOUR_IP'):8080"
echo ""
echo "按 Ctrl+C 停止服务"
echo ""

cd "$(dirname "$0")"
python3 app.py

