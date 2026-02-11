# Stock Monitor Skill

**实时美股监控技能，使用Alpha Vantage API获取股票数据**

## 配置

### API密钥
请从以下位置设置API密钥：

**选项1：环境变量**
```bash
export ALPHA_VANTAGE_API_KEY=你的密钥
```

**选项2：密钥文件**
```bash
echo "你的密钥" > ~/.openclaw/alpha_vantage_key
```

**获取密钥：**
1. 访问 https://www.alphavantage.co
2. 注册并获取免费API密钥
3. 按上述方式配置

### 支持的股票
- **指数ETF**: SPY, QQQ, DIA, VOO
- **科技股**: AAPL, MSFT, GOOGL, AMZN, TSLA
- **其他**: 支持所有美股代码

## 使用方法

### 基本使用
```bash
# 运行监控脚本
python stock_monitor.py
```

### 自定义股票列表
```python
from stock_monitor import AlphaVantageStock

stock = AlphaVantageStock()
symbols = ['AAPL', 'MSFT', 'TSLA', 'NVDA']
results = stock.get_daily_summary(symbols)
```

### 获取单个股票
```python
quote = stock.get_quote('AAPL')
print(f"苹果股价: ${quote.get('05. price')}")
```

## API功能

### 1. 实时报价
```python
# 获取最新报价
quote = stock.get_quote('SPY')
```

### 2. 批量查询
```python
# 查询多个股票
symbols = ['AAPL', 'GOOGL', 'MSFT']
results = stock.get_daily_summary(symbols)
```

### 3. 格式化报告
```python
# 生成格式化报告
report = stock.format_report(results)
print(report)
```

## 定期监控

### 每日检查
```bash
# 每日收盘后检查
0 17 * * 1-5 python stock_monitor.py
```

### 添加到Heartbeat
在HEARTBEAT.md中添加:
```markdown
## 美股监控
- [ ] 检查美股收盘数据
- [ ] 生成当日报告
- [ ] 保存历史数据
```

## 数据字段说明

| 字段 | 说明 |
|------|------|
| 05. price | 当前价格 |
| 09. change | 涨跌金额 |
| 10. change percent | 涨跌百分比 |
| 06. volume | 成交量 |
| 03. high | 今日最高 |
| 04. low | 今日最低 |

## 错误处理

### API限制
Alpha Vantage免费版限制:
- 5次/分钟 API调用
- 500次/天 API调用

### 错误代码
- `API限制`: 超过调用限制
- `未找到数据`: 股票代码错误
- `网络错误`: 连接问题

## 扩展功能

### 历史数据
```python
# 获取历史数据（需要Premium API）
params = {
    'function': 'TIME_SERIES_DAILY',
    'symbol': 'AAPL',
    'apikey': api_key
}
```

### 技术指标
```python
# 获取技术指标
params = {
    'function': 'RSI',
    'symbol': 'AAPL',
    'interval': 'daily',
    'time_period': 14,
    'series_type': 'close',
    'apikey': api_key
}
```

## 配置管理

### 更新密钥
```bash
# 更新API密钥
echo "新密钥" > ~/.openclaw/alpha_vantage_key
```

### 环境变量
```bash
# 设置环境变量
export ALPHA_VANTAGE_API_KEY=R4MKJRGWX0WLUPX5
```

## 注意事项

1. **免费版限制**: 注意API调用频率
2. **市场时间**: 美股交易时间获取实时数据
3. **数据延迟**: 免费版可能有15分钟延迟
4. **备份密钥**: 妥善保存API密钥

## 示例输出
```
============================================================
美股市场报告 - 2026-02-10 21:03
============================================================

▲ SPY (上涨):
  当前价格: $450.25
  涨跌: +2.15 (+0.48%)
  成交量: 45,123,456
  今日区间: $447.50 - $452.10
```

## 维护

### 定期检查
- 每月检查API密钥状态
- 更新支持的股票列表
- 备份历史数据

### 问题解决
1. API失效 → 重新获取密钥
2. 数据错误 → 检查股票代码
3. 网络问题 → 重试或检查连接

---
**API密钥**: R4MKJRGWX0WLUPX5  
**最后更新**: 2026-02-10  
**技能状态**: 已配置 ✅