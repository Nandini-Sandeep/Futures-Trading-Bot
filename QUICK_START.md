# Quick Start Guide - Binance Trading Bot

## 🚀 Installation (One Time Setup)

```bash
# 1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Verify .env file has your API credentials
# Already configured with testnet keys
```

## 📋 Usage Commands

### MARKET Orders (Execute Immediately)

```bash
# BUY Bitcoin
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

# SELL Ethereum
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.02

# BUY BNB
python cli.py --symbol BNBUSDT --side BUY --type MARKET --quantity 0.9
```

### LIMIT Orders (Execute at Specific Price)

```bash
# BUY Bitcoin at $50,000
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.002 --price 50000

# SELL Ethereum at $2,500
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.02 --price 2500

# BUY SOL at $100
python cli.py --symbol SOLUSDT --side BUY --type LIMIT --quantity 1 --price 75
```

## 📊 Common Trading Pairs

| Symbol | Description |
|--------|-------------|
| BTCUSDT | Bitcoin / USDT |
| ETHUSDT | Ethereum / USDT |
| BNBUSDT | Binance Coin / USDT |
| SOLUSDT | Solana / USDT |
| ADAUSDT | Cardano / USDT |
| XRPUSDT | Ripple / USDT |

## 📝 Check Logs

```bash
# View logs
cat logs/trading_bot.log           # macOS/Linux
type logs\trading_bot.log          # Windows

# View last 20 lines
tail -20 logs/trading_bot.log      # macOS/Linux
Get-Content logs\trading_bot.log -Tail 20   # Windows PowerShell
```

## ✅ Expected Output

```
==================================================
----- ORDER SUMMARY -----
==================================================
Symbol:   BTCUSDT
Side:     BUY
Type:     MARKET
Quantity: 0.001
==================================================

==================================================
----- ORDER RESPONSE -----
==================================================
Order ID:      123456789
Status:        FILLED
Executed Qty:  0.001
Avg Price:     50234.56
Client Order:  web_abc123def456
==================================================

✅ Order placed successfully!
```

## ❌ Common Errors

### "Price is required for LIMIT orders"
```bash
# Fix: Add --price parameter
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

### "Invalid symbol"
```bash
# Fix: Use correct Binance Futures symbols (uppercase, with USDT)
# ❌ Wrong: btcusd, BTC-USDT, BTC/USDT
# ✅ Correct: BTCUSDT, ETHUSDT, BNBUSDT
```

### "Quantity must be greater than 0"
```bash
# Fix: Use positive quantity
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## 🧪 Testing Checklist

Run these commands to test your bot:

```bash
# Test 1: MARKET BUY
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# Test 2: MARKET SELL
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01

# Test 3: LIMIT BUY
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000

# Test 4: LIMIT SELL
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 2500
```

After each test, check `logs/trading_bot.log` for details.

## 🔧 Troubleshooting

### Virtual Environment Issues
```bash
# Deactivate current venv
deactivate

# Recreate venv
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Import Errors
```bash
# Ensure you're in the project root directory
cd c:\Users\sande\Downloads\Intern24\Binance_Trading_Bot

# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### API Connection Issues
- Check internet connection
- Verify testnet is accessible: https://testnet.binancefuture.com
- Sync your system clock

## 📚 Help

```bash
# Show all available options
python cli.py --help
```

## 🎯 Key Files

- `cli.py` - Main entry point
- `bot/client.py` - Binance client setup
- `bot/orders.py` - Order placement logic
- `bot/validators.py` - Input validation
- `bot/logging_conflict.py` - Logging configuration
- `logs/trading_bot.log` - All operation logs
- `.env` - API credentials (DO NOT SHARE)

## 📦 Submission Checklist

Before submitting:
- [ ] Run at least 1 MARKET order
- [ ] Run at least 1 LIMIT order
- [ ] Verify `logs/trading_bot.log` contains both orders
- [ ] Ensure `.env` is in `.gitignore`
- [ ] README.md is complete
- [ ] All code files have docstrings
- [ ] No syntax errors (`python -m py_compile cli.py`)

## 🚀 Next Steps

1. **Test the bot** with the commands above
2. **Review logs** in `logs/trading_bot.log`
3. **Read** `IMPLEMENTATION_GUIDE.md` for detailed explanations
4. **Submit** to GitHub or as a zip file

Good luck! 🎉
