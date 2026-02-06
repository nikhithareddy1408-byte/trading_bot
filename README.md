
# Binance Futures Trading Bot (CLI)
A command-line trading bot built for the Binance Futures Testnet. It demonstrates placing MARKET and LIMIT orders, checking balances, viewing open orders, and canceling orders. All actions are logged in `trading.log` for proof of functionality.
## Setup
1. Clone the repository or unzip the folder.
2. Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate   # Windows
   source venv/bin/activate # Linux/Mac
   pip install -r requirements.txt
   set BINANCE_API_KEY=your_testnet_key
set BINANCE_API_SECRET=your_testnet_secret
python -m cli balance
python -m cli place BTCUSDT SELL LIMIT 0.01 --price 100000
python -m cli place BTCUSDT BUY MARKET 0.01
python -m cli orders
python -m cli cancel BTCUSDT <OrderId>
## Logs
All actions are logged in `trading.log`.  
Include at least one MARKET order and one LIMIT order in your submission so the log shows proof of functionality.

## Assumptions
- This bot uses Binance Futures Testnet (USDT-M).  
- API keys must be generated from [https://testnet.binancefuture.com](https://testnet.binancefuture.com).  
- Ensure your virtual environment is activated before running commands.  
- The bot is designed for demonstration purposes and not for live trading.

## Project Structure
## Project Structure
trading_bot/
  cli.py              # Command-line interface
  client.py           # Binance client setup
  orders.py           # Order placement and cancellation logic
  validators.py       # Input validation
  logging_config.py   # Logging setup
  requirements.txt    # Dependencies
  README.md           # Documentation
  trading.log         # Execution logs
## Features
- Command-line interface built with Typer
- Supports MARKET and LIMIT orders
- Order validation to prevent invalid inputs
- Logging of all actions to `trading.log`
- Easy setup with `requirements.txt`

## Future Improvements
- Add support for stop-limit and stop-market orders
- Implement position tracking and PnL reporting
- Enhance error handling and retry logic
- Integrate unit tests for validation and order functions









