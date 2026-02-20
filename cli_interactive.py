"""
Interactive CLI menu for Binance Futures Trading Bot.
Enhanced UX with menus, prompts, and validation messages.
"""
import sys
from binance.exceptions import BinanceAPIException
from bot.logging_conflict import setup_logging, get_logger
from bot.client import get_client
from bot.validators import validate_order_inputs
from bot.orders import place_order


def print_banner():
    """Print welcome banner."""
    print("\n" + "=" * 60)
    print("     🚀 BINANCE FUTURES TRADING BOT - INTERACTIVE MODE")
    print("=" * 60)
    print("     Testnet Environment - No Real Money")
    print("=" * 60 + "\n")


def print_menu():
    """Print main menu options."""
    print("\n" + "─" * 60)
    print("📋 MAIN MENU")
    print("─" * 60)
    print("1. Place MARKET Order (Execute Immediately)")
    print("2. Place LIMIT Order (Execute at Specific Price)")
    print("3. View Available Symbols")
    print("4. Check Account Balance")
    print("5. Exit")
    print("─" * 60)


def get_valid_choice(prompt, valid_choices):
    """Get and validate user choice."""
    while True:
        choice = input(f"\n{prompt}: ").strip()
        if choice in valid_choices:
            return choice
        print(f"❌ Invalid choice. Please choose from: {', '.join(valid_choices)}")


def get_valid_number(prompt, min_value=0):
    """Get and validate numeric input."""
    while True:
        try:
            value = input(f"\n{prompt}: ").strip()
            num = float(value)
            if num > min_value:
                return num
            print(f"❌ Value must be greater than {min_value}")
        except ValueError:
            print("❌ Invalid number. Please enter a valid numeric value.")


def get_symbol():
    """Get trading symbol with suggestions."""
    print("\n" + "─" * 60)
    print("💱 POPULAR TRADING PAIRS")
    print("─" * 60)
    print("1. BTCUSDT  - Bitcoin")
    print("2. ETHUSDT  - Ethereum")
    print("3. BNBUSDT  - Binance Coin")
    print("4. SOLUSDT  - Solana")
    print("5. ADAUSDT  - Cardano")
    print("6. XRPUSDT  - Ripple")
    print("7. Other (Enter manually)")
    print("─" * 60)
    
    choice = get_valid_choice("Select symbol [1-7]", ["1", "2", "3", "4", "5", "6", "7"])
    
    symbols = {
        "1": "BTCUSDT",
        "2": "ETHUSDT",
        "3": "BNBUSDT",
        "4": "SOLUSDT",
        "5": "ADAUSDT",
        "6": "XRPUSDT"
    }
    
    if choice == "7":
        return input("\nEnter symbol (e.g., BTCUSDT): ").strip().upper()
    return symbols[choice]


def get_side():
    """Get order side."""
    print("\n" + "─" * 60)
    print("📊 ORDER SIDE")
    print("─" * 60)
    print("1. BUY  - Open long position / Buy asset")
    print("2. SELL - Open short position / Sell asset")
    print("─" * 60)
    
    choice = get_valid_choice("Select side [1-2]", ["1", "2"])
    return "BUY" if choice == "1" else "SELL"


def print_order_summary(symbol, side, order_type, quantity, price=None):
    """Print formatted order summary."""
    print("\n" + "=" * 60)
    print("📝 ORDER CONFIRMATION")
    print("=" * 60)
    print(f"🔹 Symbol:   {symbol}")
    print(f"🔹 Side:     {side}")
    print(f"🔹 Type:     {order_type}")
    print(f"🔹 Quantity: {quantity}")
    if price:
        print(f"🔹 Price:    {price}")
    
    # Estimate notional value
    print("─" * 60)
    if price:
        notional = quantity * price
        print(f"💰 Estimated Value: ~${notional:.2f} USDT")
    print("⚠️  Minimum order value: $100 USDT")
    print("=" * 60)


def confirm_order():
    """Ask for order confirmation."""
    choice = get_valid_choice("\n🤔 Confirm order? [y/n]", ["y", "n", "Y", "N"])
    return choice.lower() == "y"


def print_order_response(response):
    """Print formatted order response."""
    print("\n" + "=" * 60)
    print("✅ ORDER EXECUTED SUCCESSFULLY!")
    print("=" * 60)
    print(f"📋 Order ID:      {response.get('orderId', 'N/A')}")
    print(f"📊 Status:        {response.get('status', 'N/A')}")
    print(f"📦 Executed Qty:  {response.get('executedQty', 'N/A')}")
    print(f"💵 Avg Price:     {response.get('avgPrice', 'N/A')}")
    print(f"🔖 Client Order:  {response.get('clientOrderId', 'N/A')}")
    print("=" * 60)
    print("✨ Order details saved to logs/trading_bot.log")
    print("=" * 60 + "\n")


def place_market_order(client, logger):
    """Interactive MARKET order placement."""
    print("\n" + "⚡" * 30)
    print("  MARKET ORDER - Executes Immediately at Best Price")
    print("⚡" * 30)
    
    try:
        symbol = get_symbol()
        side = get_side()
        
        print("\n💡 TIP: Minimum order value is $100 USDT")
        print("   Examples: BTC ~0.002, ETH ~0.05, SOL ~1.5")
        
        quantity = get_valid_number("Enter quantity", min_value=0)
        
        # Validate inputs
        validate_order_inputs(symbol, side, "MARKET", quantity)
        
        # Show summary
        print_order_summary(symbol, side, "MARKET", quantity)
        
        # Confirm
        if not confirm_order():
            print("\n🚫 Order cancelled.\n")
            return
        
        # Place order
        print("\n⏳ Placing order...")
        response = place_order(client, symbol, side, "MARKET", quantity)
        print_order_response(response)
        
    except ValueError as e:
        print(f"\n❌ Validation Error: {e}\n")
    except BinanceAPIException as e:
        print(f"\n❌ API Error ({e.code}): {e.message}\n")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


def place_limit_order(client, logger):
    """Interactive LIMIT order placement."""
    print("\n" + "🎯" * 30)
    print("  LIMIT ORDER - Executes at Your Specified Price")
    print("🎯" * 30)
    
    try:
        symbol = get_symbol()
        side = get_side()
        
        print("\n💡 TIP: Minimum order value is $100 USDT")
        print("   Examples: BTC ~0.002, ETH ~0.05, SOL ~1.5")
        
        quantity = get_valid_number("Enter quantity", min_value=0)
        price = get_valid_number("Enter limit price", min_value=0)
        
        # Validate inputs
        validate_order_inputs(symbol, side, "LIMIT", quantity, price)
        
        # Show summary
        print_order_summary(symbol, side, "LIMIT", quantity, price)
        
        # Confirm
        if not confirm_order():
            print("\n🚫 Order cancelled.\n")
            return
        
        # Place order
        print("\n⏳ Placing order...")
        response = place_order(client, symbol, side, "LIMIT", quantity, price)
        print_order_response(response)
        
    except ValueError as e:
        print(f"\n❌ Validation Error: {e}\n")
    except BinanceAPIException as e:
        print(f"\n❌ API Error ({e.code}): {e.message}\n")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}\n")


def view_symbols():
    """Display available trading symbols."""
    print("\n" + "=" * 60)
    print("💱 AVAILABLE TRADING PAIRS (Testnet)")
    print("=" * 60)
    print("🪙  BTCUSDT  - Bitcoin / USDT")
    print("💎  ETHUSDT  - Ethereum / USDT")
    print("🔶  BNBUSDT  - Binance Coin / USDT")
    print("☀️  SOLUSDT  - Solana / USDT")
    print("💙  ADAUSDT  - Cardano / USDT")
    print("💧  XRPUSDT  - Ripple / USDT")
    print("🌙  DOGEUSDT - Dogecoin / USDT")
    print("🔴  DOTUSDT  - Polkadot / USDT")
    print("=" * 60)
    print("\n💡 TIP: Use uppercase symbols (e.g., BTCUSDT)")
    print("=" * 60 + "\n")


def check_balance(client, logger):
    """Check account balance."""
    print("\n⏳ Fetching account information...\n")
    try:
        account = client.futures_account()
        balance = account.get('totalWalletBalance', 'N/A')
        available = account.get('availableBalance', 'N/A')
        
        print("=" * 60)
        print("💰 ACCOUNT BALANCE (Testnet)")
        print("=" * 60)
        print(f"Total Balance:     {balance} USDT")
        print(f"Available Balance: {available} USDT")
        print("=" * 60)
        print("💡 This is testnet - not real money!")
        print("=" * 60 + "\n")
        
    except Exception as e:
        print(f"❌ Error fetching balance: {e}\n")


def main():
    """Main interactive CLI loop."""
    # Set up logging
    setup_logging()
    logger = get_logger(__name__)
    
    # Print banner
    print_banner()
    
    # Initialize client
    try:
        print("⏳ Connecting to Binance Futures Testnet...")
        client = get_client()
        print("✅ Connected successfully!\n")
    except Exception as e:
        print(f"❌ Failed to connect: {e}")
        print("Please check your .env file and API credentials.\n")
        return 1
    
    # Main menu loop
    while True:
        print_menu()
        choice = get_valid_choice("Select option [1-5]", ["1", "2", "3", "4", "5"])
        
        if choice == "1":
            place_market_order(client, logger)
        elif choice == "2":
            place_limit_order(client, logger)
        elif choice == "3":
            view_symbols()
        elif choice == "4":
            check_balance(client, logger)
        elif choice == "5":
            print("\n" + "=" * 60)
            print("👋 Thanks for using Binance Trading Bot!")
            print("📝 Check logs/trading_bot.log for all activity")
            print("=" * 60 + "\n")
            return 0


if __name__ == "__main__":
    sys.exit(main())
