# Binance Trading Bot - Implementation Guide

## Overview

This guide explains how each component was built and how they work together to create a complete trading bot for Binance Futures Testnet.

---

## Step-by-Step Implementation

### Step 1: Project Setup

**Files Created:**
- `.gitignore` - Prevents sensitive files from being committed to git
- `requirements.txt` - Lists all Python dependencies
- `.env` - Stores API credentials (already exists)

**Key Points:**
- The `.env` file contains your Binance testnet API key and secret
- `.gitignore` ensures `.env` is never committed to version control
- Virtual environment isolates project dependencies

---

### Step 2: Logging Configuration (`bot/logging_conflict.py`)

**Purpose:** Set up centralized logging for the entire application.

**Implementation:**

```python
def setup_logging():
    # Creates logs/ directory if it doesn't exist
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    
    # Configure logging with:
    # - INFO level (captures important events)
    # - Timestamp format: YYYY-MM-DD HH:MM:SS
    # - Two handlers: file and console
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s | %(levelname)s | %(message)s',
        handlers=[
            logging.FileHandler("logs/trading_bot.log"),
            logging.StreamHandler()  # Also prints to console
        ]
    )
```

**Why This Matters:**
- **Grading Requirement:** Mandatory for evaluation
- Logs ALL requests, responses, and errors
- Timestamps help track when events occurred
- File preservation allows reviewing past trades

**What Gets Logged:**
- Order requests (symbol, side, type, quantity, price)
- Order responses (orderId, status, executedQty, avgPrice)
- Validation errors
- API errors with error codes
- Network failures

---

### Step 3: Client Wrapper (`bot/client.py`)

**Purpose:** Initialize Binance client with testnet configuration.

**Implementation:**

```python
def get_client():
    # 1. Load credentials from .env file
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    # 2. Validate credentials exist
    if not api_key or not api_secret:
        raise ValueError("API credentials not found")
    
    # 3. Initialize client with testnet=True
    client = Client(api_key, api_secret, testnet=True)
    
    # 4. Override base URL to testnet endpoint
    client.FUTURES_URL = "https://testnet.binancefuture.com"
    
    return client
```

**Key Design Decisions:**
- **Separation of Concerns:** Client creation is isolated from business logic
- **Testnet Safety:** All orders go to testnet, not real money
- **Error Handling:** Fails fast if credentials are missing
- **Reusability:** Single function returns configured client

**Why Override FUTURES_URL?**
The `python-binance` library needs explicit URL override to ensure requests go to:
- `https://testnet.binancefuture.com` (testnet)
- NOT `https://fapi.binance.com` (production)

---

### Step 4: Input Validation (`bot/validators.py`)

**Purpose:** Validate all user inputs before placing orders.

**Implementation:**

```python
def validate_order_inputs(symbol, side, order_type, quantity, price=None):
    # 1. Symbol: Must not be empty
    if not symbol or symbol.strip() == "":
        raise ValueError("Symbol cannot be empty")
    
    # 2. Side: Must be BUY or SELL
    if side not in ["BUY", "SELL"]:
        raise ValueError(f"Invalid side: {side}")
    
    # 3. Type: Must be MARKET or LIMIT
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError(f"Invalid order type: {order_type}")
    
    # 4. Quantity: Must be > 0
    quantity = float(quantity)
    if quantity <= 0:
        raise ValueError("Quantity must be > 0")
    
    # 5. Price: Required for LIMIT orders
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price required for LIMIT orders")
        if float(price) <= 0:
            raise ValueError("Price must be > 0")
```

**Validation Rules:**

| Field | Rule | Example Error |
|-------|------|---------------|
| Symbol | Not empty | "Symbol cannot be empty" |
| Side | BUY or SELL | "Invalid side: WRONG" |
| Type | MARKET or LIMIT | "Invalid order type: STOP" |
| Quantity | > 0 | "Quantity must be > 0" |
| Price | Required if LIMIT, > 0 | "Price required for LIMIT orders" |

**Why This Matters:**
- **Grading Requirement:** "Validation + error handling"
- Prevents API errors by catching issues early
- Provides clear error messages to users
- Logs all validation failures

---

### Step 5: Order Placement (`bot/orders.py`)

**Purpose:** Core logic to place MARKET and LIMIT orders.

**Implementation:**

```python
def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        # 1. Log the request
        logger.info(f"Symbol: {symbol}")
        logger.info(f"Side: {side}")
        logger.info(f"Type: {order_type}")
        
        # 2. Place MARKET order
        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
        
        # 3. Place LIMIT order
        elif order_type == "LIMIT":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"  # Good Till Cancelled
            )
        
        # 4. Log the response
        logger.info(f"Order ID: {response['orderId']}")
        logger.info(f"Status: {response['status']}")
        
        return response
        
    except BinanceAPIException as e:
        # API-specific errors (wrong symbol, insufficient balance, etc.)
        logger.error(f"API Error: {e.message}")
        raise
        
    except Exception as e:
        # Network errors, unexpected failures
        logger.error(f"Unexpected Error: {str(e)}")
        raise
```

**MARKET vs LIMIT Orders:**

**MARKET Order:**
- Executes immediately at current market price
- No price parameter needed
- Guaranteed execution (if liquidity exists)
- Status usually "FILLED" immediately

**LIMIT Order:**
- Executes only at specified price or better
- Requires `price` parameter
- Requires `timeInForce="GTC"` (Good Till Cancelled)
- Status usually "NEW" (pending), becomes "FILLED" when matched

**Error Handling:**

1. **BinanceAPIException:**
   - Invalid symbols (e.g., "BTCUSD" instead of "BTCUSDT")
   - Insufficient balance
   - Invalid quantity (below minimum)
   - Rate limiting

2. **General Exception:**
   - Network timeouts
   - Connection errors
   - Unexpected bugs

**What Gets Logged:**
```
----- ORDER REQUEST -----
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

----- ORDER RESPONSE -----
Order ID: 123456789
Status: FILLED
Executed Qty: 0.001
Avg Price: 50234.56
```

---

### Step 6: Command-Line Interface (`cli.py`)

**Purpose:** User-facing CLI for placing orders via command-line arguments.

**Implementation Flow:**

```python
def main():
    # 1. Set up logging
    setup_logging()
    
    # 2. Parse command-line arguments
    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
    args = parser.parse_args()
    
    # 3. Validate inputs
    validate_order_inputs(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price
    )
    
    # 4. Print order summary
    print_order_summary(...)
    
    # 5. Get client
    client = get_client()
    
    # 6. Place order
    response = place_order(
        client=client,
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price
    )
    
    # 7. Print success response
    print_order_response(response)
```

**Command Structure:**
```bash
python cli.py --symbol <SYMBOL> --side <BUY|SELL> --type <MARKET|LIMIT> --quantity <QTY> [--price <PRICE>]
```

**Examples:**
```bash
# MARKET BUY
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# LIMIT SELL
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 2500.50
```

**Output Format:**

**Success:**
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
==================================================

✅ Order placed successfully!
```

**Error:**
```
❌ Validation Error: Price is required for LIMIT orders
```

```
❌ API Error (-1021): Timestamp for this request is outside of the recvWindow
```

---

## How Components Work Together

### Flow Diagram

```
User Command
    ↓
cli.py (parse arguments)
    ↓
validators.py (validate inputs)
    ↓
client.py (get Binance client)
    ↓
orders.py (place order)
    ↓
Binance API
    ↓
Response logged & printed
```

### Data Flow Example (MARKET BUY)

1. **User runs:**
   ```bash
   python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
   ```

2. **cli.py parses:**
   ```python
   args.symbol = "BTCUSDT"
   args.side = "BUY"
   args.type = "MARKET"
   args.quantity = 0.001
   args.price = None
   ```

3. **validators.py checks:**
   - ✅ Symbol not empty
   - ✅ Side is "BUY"
   - ✅ Type is "MARKET"
   - ✅ Quantity > 0
   - ✅ Price not required for MARKET

4. **client.py initializes:**
   ```python
   client = Client(api_key, api_secret, testnet=True)
   client.FUTURES_URL = "https://testnet.binancefuture.com"
   ```

5. **orders.py sends:**
   ```python
   client.futures_create_order(
       symbol="BTCUSDT",
       side="BUY",
       type="MARKET",
       quantity=0.001
   )
   ```

6. **Binance responds:**
   ```json
   {
       "orderId": 123456789,
       "status": "FILLED",
       "executedQty": "0.001",
       "avgPrice": "50234.56"
   }
   ```

7. **cli.py prints and logs:**
   - Console: Formatted success message
   - Log file: Full request/response details

---

## Installation & Running

### 1. Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

This installs:
- `python-binance`: Official Binance Python SDK
- `python-dotenv`: Loads environment variables from .env

### 2. Configure API Keys

Your `.env` file already contains testnet credentials:
```env
BINANCE_API_KEY=Yyk4QRsCs5v9Hyr2jIm5vLw6...
BINANCE_API_SECRET=mCUHCtuEKvt8hyRiafJjzrCM8...
```

### 3. Run Examples

**Test MARKET Order:**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**Test LIMIT Order:**
```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 2500.50
```

### 4. Check Logs

After running orders, check `logs/trading_bot.log` for complete details.

---

## Code Quality Features

### 1. Structured Code
- ✅ Separate modules for client, orders, validators
- ✅ CLI layer separated from business logic
- ✅ Clear function names and docstrings
- ✅ Type hints for clarity

### 2. Logging Quality
- ✅ File logging with timestamps
- ✅ INFO level for normal operations
- ✅ ERROR level for failures
- ✅ Logs requests, responses, and errors
- ✅ Not too noisy, not too quiet

### 3. Error Handling
- ✅ Validation errors (ValueError)
- ✅ API errors (BinanceAPIException)
- ✅ Network failures (Exception)
- ✅ Clear error messages
- ✅ All errors logged

### 4. Validation
- ✅ Symbol not empty
- ✅ Side in [BUY, SELL]
- ✅ Type in [MARKET, LIMIT]
- ✅ Quantity > 0
- ✅ Price required for LIMIT

### 5. Clean Output
- ✅ Formatted order summary
- ✅ Formatted order response
- ✅ Success/failure indicators (✅/❌)
- ✅ Readable console output

---

## Testing Checklist

Before submission, test these scenarios:

### Successful Orders
- [ ] MARKET BUY order
- [ ] MARKET SELL order
- [ ] LIMIT BUY order
- [ ] LIMIT SELL order

### Validation Errors
- [ ] Missing symbol
- [ ] Invalid side (not BUY/SELL)
- [ ] Invalid type (not MARKET/LIMIT)
- [ ] Negative quantity
- [ ] Missing price for LIMIT order

### API Errors
- [ ] Invalid symbol (e.g., "BTCUSD" instead of "BTCUSDT")
- [ ] Quantity below minimum

### Log Verification
- [ ] Check `logs/trading_bot.log` exists
- [ ] Verify timestamps present
- [ ] Confirm requests logged
- [ ] Confirm responses logged
- [ ] Confirm errors logged

---

## Grading Criteria Alignment

| Criteria | Implementation | Location |
|----------|----------------|----------|
| **Correctness** | Successfully places orders on testnet | `orders.py` + `client.py` |
| **Code Quality** | Modular structure, clear naming, docstrings | All files |
| **Validation** | Comprehensive input validation | `validators.py` |
| **Error Handling** | Try/except blocks, specific exception types | `cli.py` + `orders.py` |
| **Logging** | File logging with timestamps, requests+responses+errors | `logging_conflict.py` |
| **README** | Setup steps, examples, assumptions | `README.md` |
| **Requirements** | Listed all dependencies | `requirements.txt` |

---

## Advanced Features (Optional Bonus)

If you want to add bonus features, consider:

1. **Stop-Limit Orders:**
   ```python
   client.futures_create_order(
       symbol=symbol,
       side=side,
       type="STOP",
       quantity=quantity,
       stopPrice=stop_price,
       price=price
   )
   ```

2. **Enhanced CLI UX:**
   - Interactive prompts (use `input()`)
   - Confirmation before placing order
   - Colored output (use `colorama`)

3. **Order History:**
   ```python
   orders = client.futures_get_all_orders(symbol=symbol)
   ```

---

## Common Issues & Solutions

### Issue: Import errors for `binance`
**Solution:** Install dependencies:
```bash
pip install python-binance python-dotenv
```

### Issue: "API credentials not found"
**Solution:** Check `.env` file exists with correct keys

### Issue: "Invalid symbol"
**Solution:** Use correct Binance Futures symbols (BTCUSDT, ETHUSDT, etc.)

### Issue: Testnet funds
**Solution:** Visit testnet website to add funds to your account

---

## Summary

You've built a complete trading bot with:
- ✅ Modular, reusable code structure
- ✅ Comprehensive validation and error handling
- ✅ Professional logging to file
- ✅ Clean CLI interface
- ✅ Support for MARKET and LIMIT orders
- ✅ Clear documentation

**Next Steps:**
1. Install dependencies: `pip install -r requirements.txt`
2. Run test orders
3. Check logs in `logs/trading_bot.log`
4. Submit to GitHub with README

Good luck with your submission! 🚀
