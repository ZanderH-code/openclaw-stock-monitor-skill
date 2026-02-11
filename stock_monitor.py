#!/usr/bin/env python3
"""
Stock Monitor Skill for OpenClaw
Real-time stock data using Alpha Vantage API
"""

import os
import sys
import time
import requests
from datetime import datetime

class StockMonitor:
    """Stock monitoring class"""
    
    def __init__(self, api_key=None):
        self.api_key = api_key
        if not self.api_key:
            self.api_key = self._load_api_key()
        self.base_url = "https://www.alphavantage.co/query"
        
    def _load_api_key(self):
        """Load API key from various sources"""
        # 1. Environment variable
        key = os.environ.get('ALPHA_VANTAGE_API_KEY')
        if key:
            return key
        
        # 2. Key file
        key_files = [
            os.path.expanduser('~/.openclaw/alpha_vantage_key'),
            os.path.expanduser('~/.alpha_vantage_key'),
            'alpha_vantage_key'
        ]
        
        for key_file in key_files:
            if os.path.exists(key_file):
                try:
                    with open(key_file, 'r') as f:
                        return f.read().strip()
                except:
                    pass
        
        return None
    
    def get_quote(self, symbol):
        """Get stock quote"""
        params = {
            'function': 'GLOBAL_QUOTE',
            'symbol': symbol,
            'apikey': self.api_key
        }
        
        try:
            response = requests.get(self.base_url, params=params, timeout=10)
            data = response.json()
            
            if 'Global Quote' in data:
                quote = data['Global Quote']
                return {
                    'symbol': symbol,
                    'price': quote.get('05. price', 'N/A'),
                    'change': quote.get('09. change', 'N/A'),
                    'change_percent': quote.get('10. change percent', 'N/A'),
                    'volume': quote.get('06. volume', 'N/A'),
                    'high': quote.get('03. high', 'N/A'),
                    'low': quote.get('04. low', 'N/A')
                }
            elif 'Note' in data:
                return {'symbol': symbol, 'error': 'API limit reached'}
            else:
                return {'symbol': symbol, 'error': 'No data found'}
                
        except Exception as e:
            return {'symbol': symbol, 'error': str(e)}
    
    def get_batch_quotes(self, symbols, delay=2):
        """Get multiple stock quotes with delay to avoid API limits"""
        results = []
        
        for i, symbol in enumerate(symbols):
            result = self.get_quote(symbol)
            results.append(result)
            
            # Add delay between requests (except last one)
            if i < len(symbols) - 1:
                time.sleep(delay)
        
        return results
    
    def format_report(self, results, title="Stock Market Report"):
        """Format results into readable report"""
        report = []
        report.append("=" * 60)
        report.append(f"{title} - {datetime.now().strftime('%Y-%m-%d %H:%M')}")
        report.append("=" * 60)
        report.append("")
        
        successful = [r for r in results if 'error' not in r and r.get('price') != 'N/A']
        failed = [r for r in results if 'error' in r or r.get('price') == 'N/A']
        
        if successful:
            report.append("SUCCESSFUL QUOTES:")
            report.append("")
            for result in successful:
                symbol = result['symbol']
                price = result['price']
                change = result['change']
                percent = result['change_percent']
                volume = result['volume']
                
                if float(change) >= 0:
                    report.append(f"  {symbol}: ${price} (+{change}, +{percent})")
                else:
                    report.append(f"  {symbol}: ${price} ({change}, {percent})")
                report.append(f"     Volume: {volume}")
                report.append("")
        
        if failed:
            report.append("FAILED QUOTES:")
            report.append("")
            for result in failed:
                symbol = result['symbol']
                error = result.get('error', 'Data missing')
                report.append(f"  {symbol}: {error}")
            report.append("")
        
        # Add API usage notes
        report.append("NOTES:")
        report.append("  • Alpha Vantage free tier: 5 requests/minute")
        report.append("  • Add delay between requests to avoid limits")
        report.append("  • Some symbols may not be supported")
        
        return "\n".join(report)

def main():
    """Main function for standalone use"""
    if len(sys.argv) > 1:
        symbols = sys.argv[1:]
    else:
        # Default symbols
        symbols = ['SPY', 'AAPL', 'MSFT', 'GOOGL']
    
    print(f"Stock Monitor - Querying {len(symbols)} symbols")
    print("-" * 40)
    
    monitor = StockMonitor()
    
    if not monitor.api_key:
        print("ERROR: No API key found")
        print("\nSetup instructions:")
        print("  1. Get free API key from: https://www.alphavantage.co")
        print("  2. Set environment variable:")
        print("     export ALPHA_VANTAGE_API_KEY=your_key")
        print("  3. Or create key file:")
        print("     echo 'your_key' > ~/.alpha_vantage_key")
        sys.exit(1)
    
    print(f"API Key: {monitor.api_key[:8]}...")
    print()
    
    # Get quotes with delay
    results = monitor.get_batch_quotes(symbols, delay=2)
    
    # Generate report
    report = monitor.format_report(results)
    print(report)
    
    # Save to file
    timestamp = datetime.now().strftime('%Y%m%d_%H%M')
    filename = f"stock_report_{timestamp}.txt"
    
    with open(filename, 'w') as f:
        f.write(report)
    
    print(f"\nReport saved to: {filename}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nOperation cancelled")
        sys.exit(0)
    except Exception as e:
        print(f"\nERROR: {e}")
        sys.exit(1)