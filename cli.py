"""
Command-Line Interface for Binance Futures Trading Bot.
Allows users to place MARKET and LIMIT orders via command-line arguments.
"""
import argparse
import sys
from binance.exceptions import BinanceAPIException
from bot.logging_conflict import setup_logging, get_logger
from bot.client import get_client
from bot.validators import validate_order_inputs
from bot.orders import place_order


def print_order_summary(symbol, side, order_type, quantity, price=None):
    """Print formatted order summary."""
    print("\n" + "=" * 50)
    print("----- ORDER SUMMARY -----")
    print("=" * 50)
    print(f"Symbol:   {symbol}")
    print(f"Side:     {side}")
    print(f"Type:     {order_type}")
    print(f"Quantity: {quantity}")
    if price:
        print(f"Price:    {price}")
    print("=" * 50)


def print_order_response(response):
    """Print formatted order response."""
    print("\n" + "=" * 50)
    print("----- ORDER RESPONSE -----")
    print("=" * 50)
    print(f"Order ID:      {response.get('orderId', 'N/A')}")
    print(f"Status:        {response.get('status', 'N/A')}")
    print(f"Executed Qty:  {response.get('executedQty', 'N/A')}")
    print(f"Avg Price:     {response.get('avgPrice', 'N/A')}")
    print(f"Client Order:  {response.get('clientOrderId', 'N/A')}")
    print("=" * 50)
    print("\n✅ Order placed successfully!\n")


def main():
    """Main CLI entry point."""
    # Set up logging first
    setup_logging()
    logger = get_logger(__name__)
    
    # Create argument parser
    parser = argparse.ArgumentParser(
        description="Binance Futures Trading Bot - Place orders on testnet",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Place a MARKET BUY order
  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

  # Place a LIMIT SELL order
  python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 2500.50
        """
    )
    
    parser.add_argument(
        "--symbol",
        type=str,
        required=True,
        help="Trading pair symbol (e.g., BTCUSDT, ETHUSDT)"
    )
    
    parser.add_argument(
        "--side",
        type=str,
        required=True,
        choices=["BUY", "SELL"],
        help="Order side: BUY or SELL"
    )
    
    parser.add_argument(
        "--type",
        type=str,
        required=True,
        choices=["MARKET", "LIMIT"],
        help="Order type: MARKET or LIMIT"
    )
    
    parser.add_argument(
        "--quantity",
        type=float,
        required=True,
        help="Order quantity (must be greater than 0)"
    )
    
    parser.add_argument(
        "--price",
        type=float,
        required=False,
        help="Order price (required for LIMIT orders)"
    )
    
    # Parse arguments
    args = parser.parse_args()
    
    try:
        # Validate inputs
        logger.info("Starting order validation...")
        validate_order_inputs(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )
        logger.info("Validation successful")
        
        # Print order summary
        print_order_summary(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )
        
        # Get Binance client
        logger.info("Initializing Binance client...")
        client = get_client()
        logger.info(f"Futures Account Info: {client.futures_account()}")
        
        # Place the order
        logger.info("Placing order...")
        response = place_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )
        
        # Print success response
        print_order_response(response)
        
        return 0
        
    except ValueError as e:
        # Handle validation errors
        logger.error(f"Validation Error: {str(e)}")
        print(f"\n❌ Validation Error: {str(e)}\n")
        return 1
        
    except BinanceAPIException as e:
        # Handle Binance API errors
        logger.error(f"Binance API Error: {e.message}")
        print(f"\n❌ API Error ({e.code}): {e.message}\n")
        return 1
        
    except Exception as e:
        # Handle unexpected errors
        logger.error(f"Unexpected Error: {str(e)}", exc_info=True)
        print(f"\n❌ Unexpected error: {str(e)}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
