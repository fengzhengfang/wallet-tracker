# 🧪 测试指南

## 快速测试

### 1. 安装依赖测试

```bash
cd /Users/jinbeng/wallet_tracker
pip3 install -r requirements.txt
```

预期输出：
```
Successfully installed Flask-3.0.0 flask-cors-4.0.0 requests-2.31.0 pandas-2.1.3 numpy-1.26.2
```

### 2. 启动服务测试

```bash
python3 app.py
```

预期输出：
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://0.0.0.0:5000
```

### 3. 功能测试清单

#### ✅ 手机号验证测试
- [ ] 输入错误格式手机号（如：123）- 应显示错误
- [ ] 输入正确手机号（如：13800138000）- 应验证成功
- [ ] 验证成功后应显示钱包输入框

#### ✅ 钱包追踪测试
- [ ] 输入无效地址 - 应显示错误
- [ ] 输入有效Hyperliquid地址 - 应加载数据
- [ ] 加载时应显示loading动画
- [ ] 成功加载后应显示统计数据
- [ ] 成功加载后应显示图表
- [ ] 成功加载后应显示交易记录

#### ✅ 数据显示测试
- [ ] 图表是否正确显示净值曲线
- [ ] 持仓信息是否正确显示
- [ ] 交易记录是否按倒序排列（最新在前）
- [ ] 买入显示绿色，卖出显示红色
- [ ] 盈利显示绿色，亏损显示红色

#### ✅ 移动端测试
- [ ] 在手机浏览器打开网页
- [ ] 检查页面布局是否正常
- [ ] 测试输入框交互
- [ ] 测试按钮点击
- [ ] 测试表格滚动
- [ ] 检查图表是否可正常显示

#### ✅ 重置功能测试
- [ ] 点击重置按钮
- [ ] 应返回初始状态
- [ ] 可以重新输入新的钱包地址

### 4. API测试

#### 测试手机号验证接口

```bash
curl -X POST http://localhost:5000/api/verify-phone \
  -H "Content-Type: application/json" \
  -d '{"phone": "13800138000"}'
```

预期响应：
```json
{
  "success": true,
  "message": "验证成功",
  "verified": true
}
```

#### 测试交易数据接口

```bash
curl -X POST http://localhost:5000/api/trades \
  -H "Content-Type: application/json" \
  -d '{"phone": "13800138000", "address": "0xc20ac4dc4188660cbf555448af52694ca62b0734"}'
```

预期响应：
```json
{
  "success": true,
  "trades": [...],
  "positions": [...],
  "chart_data": [...],
  "total_equity": 10000.00,
  "realized_pnl": 0.00
}
```

### 5. 性能测试

#### 响应时间测试
- [ ] API响应时间 < 3秒
- [ ] 页面加载时间 < 1秒
- [ ] 数据渲染时间 < 2秒

#### 并发测试
- [ ] 同时打开多个标签页
- [ ] 同时发送多个请求
- [ ] 检查服务器是否稳定

### 6. 兼容性测试

#### 浏览器测试
- [ ] Chrome ✅
- [ ] Safari ✅
- [ ] Firefox ✅
- [ ] Edge ✅
- [ ] 微信内置浏览器 ✅

#### 设备测试
- [ ] iPhone (Safari)
- [ ] Android (Chrome)
- [ ] iPad (Safari)
- [ ] 桌面浏览器

### 7. 错误处理测试

#### 网络错误
- [ ] 断开网络连接
- [ ] 应显示友好的错误提示

#### 无效输入
- [ ] 空手机号
- [ ] 空钱包地址
- [ ] 错误格式输入
- [ ] 应显示相应的错误提示

#### API错误
- [ ] 无效钱包地址
- [ ] API不可用
- [ ] 超时
- [ ] 应显示友好的错误信息

## 测试结果记录

| 测试项 | 状态 | 备注 |
|--------|------|------|
| 依赖安装 | ⏳ | |
| 服务启动 | ⏳ | |
| 手机号验证 | ⏳ | |
| 钱包追踪 | ⏳ | |
| 数据展示 | ⏳ | |
| 移动端 | ⏳ | |
| 重置功能 | ⏳ | |
| API接口 | ⏳ | |
| 性能 | ⏳ | |
| 兼容性 | ⏳ | |
| 错误处理 | ⏳ | |

## 已知问题

暂无

## 测试环境

- OS: macOS
- Python: 3.x
- Flask: 3.0.0
- 浏览器: Chrome / Safari
- 设备: Mac / iPhone

---

**注意**: 请在实际使用前完成所有测试项 ✅

