"""
Logging configuration for the Binance Trading Bot.
Sets up file logging with timestamps to logs/trading_bot.log
"""
import logging
import os
from pathlib import Path


def setup_logging():
    """
    Configure logging for the trading bot.
    - Log file: logs/trading_bot.log
    - Log level: INFO
    - Format: timestamp | level | message
    """
    # Create logs directory if it doesn't exist
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    
    log_file = log_dir / "trading_bot.log"
    
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s | %(levelname)s | %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()  # Also log to console
        ]
    )
    
    logger = logging.getLogger(__name__)
    logger.info("=" * 60)
    logger.info("Logging initialized - Trading Bot Started")
    logger.info("=" * 60)
    
    return logger


def get_logger(name: str = __name__):
    """Get a logger instance with the specified name."""
    return logging.getLogger(name)
