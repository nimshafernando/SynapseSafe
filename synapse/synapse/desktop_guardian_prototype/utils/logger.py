"""
Structured logging module for Desktop Guardian.
"""

import logging
import sys
import config

# Create logger
logger = logging.getLogger("DesktopGuardian")
logger.setLevel(getattr(logging, config.LOG_LEVEL))

# File handler
file_handler = logging.FileHandler(config.LOG_FILE)
file_handler.setLevel(getattr(logging, config.LOG_LEVEL))

# Console handler
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(getattr(logging, config.LOG_LEVEL))

# Formatter
formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# Add handlers
if not logger.handlers:
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
