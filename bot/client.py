"""
Binance Client Wrapper for Futures Testnet.
Loads API keys and initializes the Binance client with testnet configuration.
"""
import os
from binance.client import Client
from dotenv import load_dotenv
from bot.logging_conflict import get_logger

logger = get_logger(__name__)

# Load environment variables from .env file
load_dotenv()


def get_client():
    """
    Initialize and return a Binance Futures client configured for testnet.
    
    Returns:
        Client: Configured Binance client instance with testnet enabled
        
    Raises:
        ValueError: If API credentials are not found in environment variables
    """
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        error_msg = "API credentials not found. Please set BINANCE_API_KEY and BINANCE_API_SECRET in .env file"
        logger.error(error_msg)
        raise ValueError(error_msg)
    
    # Initialize client with testnet enabled
    client = Client(api_key, api_secret, testnet=True)
    
    # Override base URLs to point to Binance Futures Testnet API endpoints
    # The correct API endpoints for testnet
    client.FUTURES_URL = "https://demo-fapi.binance.com"  # Futures testnet endpoint
    client.API_URL = "https://testnet.binance.vision/api"  # Fallback spot testnet
    
    logger.info("Binance Futures Testnet client initialized successfully")
    logger.info(f"Futures URL: {client.FUTURES_URL}")
    
    return client
print