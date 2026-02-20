"""
Order placement logic for Binance Futures Trading Bot.
Handles MARKET and LIMIT orders with comprehensive logging.
"""
import json
from binance.exceptions import BinanceAPIException
from bot.logging_conflict import get_logger

logger = get_logger(__name__)


def place_order(client, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """
    Place a futures order on Binance Testnet.
    
    Args:
        client: Binance client instance
        symbol (str): Trading pair symbol (e.g., BTCUSDT)
        side (str): Order side - 'BUY' or 'SELL'
        order_type (str): Order type - 'MARKET' or 'LIMIT'
        quantity (float): Order quantity
        price (float, optional): Order price (required for LIMIT orders)
        
    Returns:
        dict: Order response from Binance API
        
    Raises:
        BinanceAPIException: If API request fails
        Exception: For any other unexpected errors
    """
    try:
        # Log the order request
        logger.info("-" * 60)
        logger.info("PLACING ORDER")
        logger.info("-" * 60)
        logger.info(f"Symbol: {symbol}")
        logger.info(f"Side: {side}")
        logger.info(f"Type: {order_type}")
        logger.info(f"Quantity: {quantity}")
        if price:
            logger.info(f"Price: {price}")
        
        # Place order based on type
        if order_type == "MARKET":
            logger.info("Submitting MARKET order...")
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
        elif order_type == "LIMIT":
            logger.info("Submitting LIMIT order...")
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"  # Good Till Cancelled
            )
        else:
            error_msg = f"Unsupported order type: {order_type}"
            logger.error(error_msg)
            raise ValueError(error_msg)
        
        # Log the successful response
        logger.info("-" * 60)
        logger.info("ORDER RESPONSE")
        logger.info("-" * 60)
        logger.info(f"Order ID: {response.get('orderId', 'N/A')}")
        logger.info(f"Status: {response.get('status', 'N/A')}")
        logger.info(f"Executed Qty: {response.get('executedQty', 'N/A')}")
        logger.info(f"Avg Price: {response.get('avgPrice', 'N/A')}")
        logger.info(f"Time: {response.get('updateTime', 'N/A')}")
        logger.info("-" * 60)
        logger.info("Full Response:")
        logger.info(json.dumps(response, indent=2))
        logger.info("-" * 60)
        
        return response
        
    except BinanceAPIException as e:
        # Log API-specific errors
        logger.error("-" * 60)
        logger.error("BINANCE API ERROR")
        logger.error("-" * 60)
        logger.error(f"Status Code: {e.status_code}")
        logger.error(f"Error Code: {e.code}")
        logger.error(f"Error Message: {e.message}")
        logger.error("-" * 60)
        raise
        
    except Exception as e:
        # Log unexpected errors
        logger.error("-" * 60)
        logger.error("UNEXPECTED ERROR")
        logger.error("-" * 60)
        logger.error(f"Error Type: {type(e).__name__}")
        logger.error(f"Error Message: {str(e)}")
        logger.error("-" * 60)
        raise
