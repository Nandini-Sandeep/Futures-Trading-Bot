"""
Input validation functions for trading bot.
Validates symbol, side, order type, quantity, and price.
"""
from bot.logging_conflict import get_logger

logger = get_logger(__name__)

VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]


def validate_order_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """
    Validate all order input parameters.
    
    Args:
        symbol (str): Trading pair symbol (e.g., BTCUSDT)
        side (str): Order side - must be 'BUY' or 'SELL'
        order_type (str): Order type - must be 'MARKET' or 'LIMIT'
        quantity (float): Order quantity - must be greater than 0
        price (float, optional): Order price - required for LIMIT orders
        
    Raises:
        ValueError: If any validation check fails
    """
    # Validate symbol
    if not symbol or not isinstance(symbol, str) or symbol.strip() == "":
        error_msg = "Symbol cannot be empty"
        logger.error(f"Validation failed: {error_msg}")
        raise ValueError(error_msg)
    
    # Validate side
    if side not in VALID_SIDES:
        error_msg = f"Invalid side '{side}'. Must be one of: {VALID_SIDES}"
        logger.error(f"Validation failed: {error_msg}")
        raise ValueError(error_msg)
    
    # Validate order type
    if order_type not in VALID_ORDER_TYPES:
        error_msg = f"Invalid order type '{order_type}'. Must be one of: {VALID_ORDER_TYPES}"
        logger.error(f"Validation failed: {error_msg}")
        raise ValueError(error_msg)
    
    # Validate quantity
    try:
        quantity = float(quantity)
        if quantity <= 0:
            error_msg = "Quantity must be greater than 0"
            logger.error(f"Validation failed: {error_msg}")
            raise ValueError(error_msg)
    except (TypeError, ValueError) as e:
        error_msg = f"Invalid quantity value: {quantity}"
        logger.error(f"Validation failed: {error_msg}")
        raise ValueError(error_msg)
    
    # Validate price (required for LIMIT orders)
    if order_type == "LIMIT":
        if price is None:
            error_msg = "Price is required for LIMIT orders"
            logger.error(f"Validation failed: {error_msg}")
            raise ValueError(error_msg)
        
        try:
            price = float(price)
            if price <= 0:
                error_msg = "Price must be greater than 0"
                logger.error(f"Validation failed: {error_msg}")
                raise ValueError(error_msg)
        except (TypeError, ValueError) as e:
            error_msg = f"Invalid price value: {price}"
            logger.error(f"Validation failed: {error_msg}")
            raise ValueError(error_msg)
    
    logger.info(f"Validation passed for {order_type} {side} order: {symbol}")
    return True
