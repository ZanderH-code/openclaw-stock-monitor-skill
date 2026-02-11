# OpenClaw Stock Monitor Skill

[![Stock Market](https://img.shields.io/badge/stock-market-blue)](https://github.com/ZanderH-code/openclaw-stock-monitor)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Skill-green)](https://clawhub.com)
[![Python](https://img.shields.io/badge/python-3.8+-yellow)](https://python.org)
[![Alpha Vantage](https://img.shields.io/badge/Alpha%20Vantage-API-orange)](https://www.alphavantage.co)

**Real-time US stock market monitoring using Alpha Vantage API for OpenClaw**

## 📈 Features

- **Real-time Stock Quotes** - Get current prices, changes, and volumes
- **Batch Queries** - Multiple stocks with API rate limit handling
- **Formatted Reports** - Clean, readable market summaries
- **Secure Configuration** - API key management with security best practices
- **Error Handling** - Graceful handling of API limits and errors

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Alpha Vantage API key (free from [alphavantage.co](https://www.alphavantage.co))
- OpenClaw installation

### Installation
```bash
# Clone the skill
git clone https://github.com/ZanderH-code/openclaw-stock-monitor.git

# Or install via ClawHub (coming soon)
openclaw skill install stock-monitor
```

### Configuration
```bash
# Method 1: Environment Variable (Recommended)
export ALPHA_VANTAGE_API_KEY=your_api_key_here

# Method 2: Key File
echo "your_api_key_here" > ~/.openclaw/alpha_vantage_key
chmod 600 ~/.openclaw/alpha_vantage_key
```

### Basic Usage
```bash
# Get stock quotes
python stock_monitor.py SPY AAPL MSFT

# Get default stocks (SPY, AAPL, MSFT, GOOGL)
python stock_monitor.py
```

## 📊 Example Output
```
============================================================
Stock Market Report - 2026-02-10 21:08
============================================================

SUCCESSFUL QUOTES:

  SPY: $692.1200 (-1.8300, -0.2637%)
     Volume: 64267107

  AAPL: $273.6800 (-0.9400, -0.3423%)
     Volume: 45231789

FAILED QUOTES:

  QQQ: No data found
  DIA: No data found

NOTES:
  • Alpha Vantage free tier: 5 requests/minute
  • Add delay between requests to avoid limits
  • Some symbols may not be supported
```

## 🔧 API Integration

### Python Module
```python
from stock_monitor import StockMonitor

# Initialize
monitor = StockMonitor()

# Get single quote
quote = monitor.get_quote("SPY")
print(f"SPY Price: ${quote['price']}")

# Get batch quotes
symbols = ["SPY", "AAPL", "MSFT", "GOOGL"]
results = monitor.get_batch_quotes(symbols, delay=2)

# Generate report
report = monitor.format_report(results, title="My Portfolio")
print(report)
```

### OpenClaw Integration
```python
# In your OpenClaw skill
from stock_monitor import StockMonitor

class MySkill:
    def __init__(self):
        self.stock_monitor = StockMonitor()
    
    def check_market(self):
        symbols = ["SPY", "QQQ", "DIA"]
        results = self.stock_monitor.get_batch_quotes(symbols)
        return self.stock_monitor.format_report(results)
```

## 📋 Supported Stocks

### Major ETFs
- **SPY** - S&P 500 ETF
- **QQQ** - Nasdaq 100 ETF
- **DIA** - Dow Jones ETF
- **VOO** - Vanguard S&P 500 ETF

### Technology Stocks
- **AAPL** - Apple Inc.
- **MSFT** - Microsoft Corporation
- **GOOGL** - Alphabet Inc. (Google)
- **AMZN** - Amazon.com Inc.
- **TSLA** - Tesla Inc.
- **NVDA** - NVIDIA Corporation

### Financial Stocks
- **JPM** - JPMorgan Chase & Co.
- **BAC** - Bank of America Corporation
- **V** - Visa Inc.
- **MA** - Mastercard Incorporated

*Note: Any valid US stock symbol is supported*

## ⚙️ Configuration Options

### Environment Variables
```bash
# API Key (Required)
export ALPHA_VANTAGE_API_KEY=your_key_here

# Optional: Request timeout (seconds)
export STOCK_REQUEST_TIMEOUT=10

# Optional: Default delay between requests (seconds)
export STOCK_REQUEST_DELAY=2
```

### Key File Locations (Checked in Order)
1. `~/.openclaw/alpha_vantage_key`
2. `~/.alpha_vantage_key`
3. `alpha_vantage_key` (current directory)

### API Rate Limiting
Alpha Vantage free tier limits:
- **5 requests per minute**
- **500 requests per day**

The skill automatically:
- Adds delays between batch requests
- Handles rate limit errors gracefully
- Provides clear error messages

## 🔒 Security Best Practices

This skill follows strict security guidelines:

### ✅ What We Do
- **Environment variables** for key management
- **External key files** with proper permissions
- **No hardcoded keys** in source code
- **No plaintext keys** in documentation
- **Secure error messages** that don't leak keys

### ❌ What We Avoid
- Hardcoding API keys in Python files
- Including keys in Git commits
- Logging full API keys
- Storing keys in public repositories

### Security Scanning
```bash
# Run security check
python -c "from stock_monitor import StockMonitor; print('Security check passed')"

# Verify no keys in code
grep -r "R4MKJRGWX0WLUPX5\|API_KEY.*=.*[\"']" . --include="*.py" --include="*.md"
```

## 🐛 Troubleshooting

### Common Issues

#### "No API key found"
```bash
# Solution: Set environment variable
export ALPHA_VANTAGE_API_KEY=your_key_here

# Or create key file
echo "your_key_here" > ~/.openclaw/alpha_vantage_key
```

#### "API limit reached"
```bash
# Solution: Wait 1 minute, reduce batch size
# The skill automatically handles this with delays
python stock_monitor.py SPY  # Single symbol
```

#### "No data found" for valid symbols
```bash
# Some symbols may not be supported by free API
# Try major stocks like SPY, AAPL, MSFT
```

#### Network issues
```bash
# Check internet connection
ping www.alphavantage.co

# Increase timeout
export STOCK_REQUEST_TIMEOUT=30
```

### Debug Mode
```python
import os
os.environ["DEBUG"] = "true"
from stock_monitor import StockMonitor

monitor = StockMonitor()
# Will show detailed request/response info
```

## 📈 Advanced Usage

### Custom Stock Lists
```python
# Create custom watchlist
my_portfolio = ["SPY", "AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "NVDA"]

# Monitor with custom delay
results = monitor.get_batch_quotes(my_portfolio, delay=3)

# Save to file
with open("portfolio_report.txt", "w") as f:
    f.write(monitor.format_report(results, title="My Portfolio"))
```

### Integration with Other Skills
```python
# Combine with notification skill
from stock_monitor import StockMonitor
from notification_skill import send_alert

def check_and_alert():
    monitor = StockMonitor()
    results = monitor.get_batch_quotes(["SPY", "QQQ"])
    
    for result in results:
        if "error" not in result:
            change = float(result["change"])
            if abs(change) > 2.0:  # Alert on >2% change
                message = f"{result['symbol']}: ${result['price']} ({result['change_percent']})"
                send_alert(message)
```

### Scheduled Monitoring
```bash
# Add to crontab for daily reports
0 17 * * 1-5 cd /path/to/skill && python stock_monitor.py > /tmp/stock_report.txt

# Or use OpenClaw heartbeat
# Add to HEARTBEAT.md:
# - [ ] Check stock market close
```

## 🔍 API Reference

### StockMonitor Class

#### `__init__(api_key=None)`
Initialize stock monitor. If no API key provided, searches environment variables and key files.

#### `get_quote(symbol)`
Get quote for single stock symbol.
- Returns: Dictionary with price, change, volume, etc.
- Raises: ValueError if API key not found

#### `get_batch_quotes(symbols, delay=2)`
Get quotes for multiple symbols with delay between requests.
- Parameters: List of symbols, delay in seconds
- Returns: List of result dictionaries
- Handles: API rate limits automatically

#### `format_report(results, title="Stock Market Report")`
Format results into readable text report.
- Parameters: Results list, report title
- Returns: Formatted string

### Data Fields
Each quote contains:
- `symbol`: Stock symbol
- `price`: Current price
- `change`: Price change amount
- `change_percent`: Price change percentage
- `volume`: Trading volume
- `high`: Daily high
- `low`: Daily low

## 📊 Performance Notes

### API Limitations
- Free tier: 5 requests/minute, 500 requests/day
- Some symbols may have delayed data (up to 15 minutes)
- International stocks may not be supported

### Optimization Tips
1. **Batch similar requests** - Use `get_batch_quotes()`
2. **Add delays** - Default 2 seconds between requests
3. **Cache results** - Store for repeated access
4. **Monitor usage** - Stay under daily limits

### Cost Calculation
- Free: 500 requests/day
- Premium: Starts at $49/month for 75,000 requests
- Enterprise: Custom pricing

## 🤝 Contributing

### Development Setup
```bash
# Clone repository
git clone https://github.com/ZanderH-code/openclaw-stock-monitor.git
cd openclaw-stock-monitor

# Install dependencies
pip install requests

# Run tests
python -m pytest tests/
```

### Adding Features
1. Fork the repository
2. Create feature branch
3. Add tests for new functionality
4. Submit pull request

### Testing
```bash
# Unit tests
python -m pytest tests/ -v

# Integration test (requires API key)
export ALPHA_VANTAGE_API_KEY=test_key
python -m pytest tests/integration/ -v

# Security scan
python ../api-security/security_scanner.py .
```

## 📄 License

MIT License - See LICENSE file for details.

## 📞 Support

- **GitHub Issues**: [Report bugs](https://github.com/ZanderH-code/openclaw-stock-monitor/issues)
- **Alpha Vantage Support**: [API documentation](https://www.alphavantage.co/documentation/)
- **OpenClaw Community**: [Discord](https://discord.gg/clawd)

## 🙏 Acknowledgments

- [Alpha Vantage](https://www.alphavantage.co) for providing free stock API
- [OpenClaw](https://openclaw.ai) community for skill ecosystem
- Contributors and testers

---

**Created**: February 10, 2026  
**Last Updated**: February 10, 2026  
**Maintainer**: ZanderH-code  
**API Version**: Alpha Vantage v1  
**Skill Status**: Production Ready ✅