# 🔍 钱包追踪系统

一个支持H5移动端的区块链钱包追踪系统，实时跟踪Hyperliquid平台的钱包交易、持仓和盈亏情况。

## ✨ 核心功能

- 📱 **H5兼容**：完美适配手机浏览器
- 🔐 **手机号验证**：安全的访问控制
- 📊 **实时追踪**：跟踪链上交易数据
- 💰 **盈亏统计**：自动计算已实现和未实现盈亏
- 📈 **可视化图表**：净值曲线动态展示
- 📋 **交易记录**：按时间倒序显示所有交易
- 🎯 **持仓信息**：当前持仓和盈亏情况一目了然

## 🚀 快速开始

### 本地部署

```bash
# 1. 克隆代码
git clone https://github.com/你的用户名/wallet-tracker.git
cd wallet-tracker

# 2. 安装依赖
pip3 install -r requirements.txt

# 3. 启动服务
python3 app.py
```

访问：http://localhost:8080

### 云端部署

#### Railway 部署（推荐）

1. Fork 此仓库到你的GitHub
2. 访问 https://railway.app
3. 使用GitHub登录
4. 点击 "New Project" → "Deploy from GitHub repo"
5. 选择你的仓库
6. 等待自动部署完成

Railway会自动提供HTTPS证书和域名。

#### Render 部署

1. 访问 https://render.com
2. 注册并登录
3. 选择 "New Web Service"
4. 连接GitHub仓库
5. 配置：
   - Environment: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `python3 app.py`

#### 国内云服务（腾讯云/阿里云）

详细步骤请查看 [部署指南.md](./部署指南.md)

## 📖 使用说明

详细使用说明请查看 [使用说明.md](./使用说明.md)

## 🛠️ 技术栈

- **后端**：Flask + Python
- **前端**：HTML5 + CSS3 + JavaScript
- **图表**：Chart.js
- **API**：Hyperliquid API
- **数据处理**：Pandas

## 📝 API 接口

### POST /api/verify-phone
验证手机号

### POST /api/trades
获取交易数据

详细接口文档：查看代码注释

## ⚙️ 配置

在 `app.py` 中可以修改：

```python
INFO_URL = "https://api.hyperliquid.xyz/info"  # API地址
INITIAL_EQUITY = 10_000.0  # 初始资金
```

## 🔒 安全说明

- 当前版本使用简单的内存存储手机号验证状态
- 生产环境建议使用数据库存储
- 建议添加真实的手机验证码功能
- 可以添加IP限制、访问频率限制等安全措施

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📞 联系方式

如有问题或建议，请提交 Issue。

