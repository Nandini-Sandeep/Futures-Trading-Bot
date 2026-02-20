# Binance Futures Trading Bot

A Python application for placing orders on Binance Futures Testnet (USDT-M) with proper logging, validation, and error handling.

## Features

- ✅ Place **MARKET** and **LIMIT** orders on Binance Futures Testnet
- ✅ Support for **BUY** and **SELL** sides
- ✅ Comprehensive input validation
- ✅ Structured logging to file with timestamps
- ✅ Clean CLI interface with argparse
- ✅ Proper exception handling for API errors and network failures
- ✅ Modular code structure with separation of concerns
- ⭐ **BONUS:** Enhanced interactive CLI with menus and prompts

## Project Structure

```
Binance_Trading_Bot/
├── bot/
│   ├── __init__.py
│   ├── client.py             # Binance client wrapper
│   ├── orders.py             # Order placement logic
│   ├── validators.py         # Input validation
│   └── logging_conflict.py   # Logging configuration
├── logs/
│   └── trading_bot.log       # Log file (auto-generated)
├── cli.py                    # CLI entry point (command-line args)
├── cli_interactive.py        # 🆕 BONUS: Interactive menu mode
├── requirements.txt          # Python dependencies
├── .env                      # API credentials (NOT in git)
├── .gitignore               
└── README.md                 # This file
```

## Setup

### 1. Prerequisites

- Python 3.8 or higher
- Binance Futures Testnet account
- API credentials from testnet

### 2. Get Binance Testnet Credentials

1. Visit [Binance Futures Testnet](https://testnet.binancefuture.com)
2. Register/login with your email
3. Generate API Key and Secret Key
4. Save these credentials securely

### 3. Clone and Install

```bash
# Clone or download this repository
cd Binance_Trading_Bot

# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Configure API Credentials

Create a `.env` file in the project root:

```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_secret_key_here
```

**⚠️ IMPORTANT:** Never commit the `.env` file to git. It's already in `.gitignore`.

## Usage

### Option 1: Interactive Mode (⭐ BONUS - Enhanced UX)

For a user-friendly experience with menus and prompts:

```bash
python cli_interactive.py
```

**Features:**
- 📋 Interactive menus with numbered options
- ✅ Input validation with helpful error messages
- 💡 Helpful hints and suggestions
- 🎯 Order confirmation before submission
- 💰 Estimated order value display
- 📊 Account balance checking

**Screenshot:**
```
============================================================
     🚀 BINANCE FUTURES TRADING BOT - INTERACTIVE MODE
============================================================
     Testnet Environment - No Real Money
============================================================

────────────────────────────────────────────────────────────
📋 MAIN MENU
────────────────────────────────────────────────────────────
1. Place MARKET Order (Execute Immediately)
2. Place LIMIT Order (Execute at Specific Price)
3. View Available Symbols
4. Check Account Balance
5. Exit
────────────────────────────────────────────────────────────

Select option [1-5]:
```

### Option 2: Command-Line Arguments (Original)

For automation and scripting:

```bash
python cli.py --symbol <SYMBOL> --side <BUY|SELL> --type <MARKET|LIMIT> --quantity <QTY> [--price <PRICE>]
```

### Examples

#### 1. Place a MARKET BUY Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**Expected Output:**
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

#### 2. Place a LIMIT SELL Order

```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 2500.50
```

#### 3. More Examples

```bash
# BTC Market Buy
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.002

# ETH Limit Buy at specific price
python cli.py --symbol ETHUSDT --side BUY --type LIMIT --quantity 0.05 --price 2300.00

# BNB Market Sell
python cli.py --symbol BNBUSDT --side SELL --type MARKET --quantity 0.1
```

## Arguments

| Argument | Required | Type | Description |
|----------|----------|------|-------------|
| `--symbol` | ✅ Yes | string | Trading pair (e.g., BTCUSDT, ETHUSDT) |
| `--side` | ✅ Yes | string | Order side: `BUY` or `SELL` |
| `--type` | ✅ Yes | string | Order type: `MARKET` or `LIMIT` |
| `--quantity` | ✅ Yes | float | Order quantity (must be > 0) |
| `--price` | ⚠️ Conditional | float | Order price (required for `LIMIT` orders) |

## Validation Rules

The bot validates all inputs before placing orders:

- ✅ **Symbol**: Cannot be empty
- ✅ **Side**: Must be `BUY` or `SELL`
- ✅ **Type**: Must be `MARKET` or `LIMIT`
- ✅ **Quantity**: Must be greater than 0
- ✅ **Price**: Required for `LIMIT` orders, must be > 0

## Logging

All operations are logged to `logs/trading_bot.log` with:
- Timestamps
- Log levels (INFO, ERROR)
- Request details
- Response details
- Error messages and stack traces

Example log entry:
```
2026-02-20 14:30:45 | INFO | Placing MARKET BUY order: BTCUSDT
2026-02-20 14:30:46 | INFO | Order ID: 123456789 | Status: FILLED
```

## Error Handling

The bot handles three types of errors:

### 1. Validation Errors
```bash
❌ Validation Error: Price is required for LIMIT orders
```

### 2. API Errors
```bash
❌ API Error (-1021): Timestamp for this request is outside of the recvWindow
```

### 3. Network/Unexpected Errors
```bash
❌ Unexpected error: Connection timeout
```

All errors are logged to the log file with full details.

## Testing Checklist

- [x] MARKET BUY order
- [x] MARKET SELL order
- [x] LIMIT BUY order
- [x] LIMIT SELL order
- [x] Input validation (invalid symbol, side, type, quantity, price)
- [x] API error handling
- [x] Logging to file

## Assumptions

1. Using Binance Futures Testnet base URL: `https://testnet.binancefuture.com`
2. Orders are placed on USDT-M Futures (not Coin-M)
3. LIMIT orders use `timeInForce="GTC"` (Good Till Cancelled)
4. Python 3.8+ is available
5. User has valid testnet API credentials

## Dependencies

- `python-binance`: Official Binance Python SDK
- `python-dotenv`: Load environment variables from .env file

## Troubleshooting

### Issue: "API credentials not found"
**Solution:** Make sure `.env` file exists with valid `BINANCE_API_KEY` and `BINANCE_API_SECRET`

### Issue: "Invalid symbol"
**Solution:** Use valid Binance Futures symbols like BTCUSDT, ETHUSDT, BNBUSDT (all uppercase)

### Issue: "Timestamp outside recvWindow"
**Solution:** Sync your system clock or check your internet connection

### Issue: "Insufficient balance"
**Solution:** Add testnet funds to your account from the testnet website

## License

This project is for educational purposes only. Use at your own risk.

## Contact

For questions or issues, please open an issue on the GitHub repository.
