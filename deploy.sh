#!/bin/bash
# 一键部署脚本

echo "🚀 钱包追踪系统 - 一键部署脚本"
echo ""

# 检查Git
if ! command -v git &> /dev/null; then
    echo "❌ 错误: 未安装Git"
    exit 1
fi

# 检查是否在Git仓库中
if [ ! -d .git ]; then
    echo "📦 初始化Git仓库..."
    git init
    git branch -M main
fi

# 添加所有文件
echo "📝 添加文件到Git..."
git add .

# 提交
echo "💾 提交更改..."
git commit -m "准备部署到云端" || echo "无需提交"

# 检查是否已有远程仓库
if ! git remote | grep -q origin; then
    echo ""
    echo "⚠️  未设置GitHub远程仓库"
    echo ""
    echo "请按以下步骤操作："
    echo "1. 访问 https://github.com"
    echo "2. 创建新仓库 wallet-tracker"
    echo "3. 运行以下命令："
    echo ""
    echo "git remote add origin https://github.com/你的用户名/wallet-tracker.git"
    echo "git push -u origin main"
    echo ""
    echo "然后按照部署指南部署到Railway或Render"
    exit 0
fi

# 推送代码
echo ""
echo "🚀 推送到GitHub..."
git push origin main

echo ""
echo "✅ 代码已推送到GitHub!"
echo ""
echo "📌 下一步："
echo "1. 访问 https://railway.app"
echo "2. 点击 'New Project'"
echo "3. 选择 'Deploy from GitHub repo'"
echo "4. 选择 wallet-tracker 仓库"
echo "5. 等待自动部署"
echo ""
echo "或者部署到 Render:"
echo "1. 访问 https://render.com"
echo "2. 连接GitHub仓库"
echo "3. 一键部署"
echo ""

