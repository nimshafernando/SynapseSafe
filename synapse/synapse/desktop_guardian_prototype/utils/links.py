"""
URL and browser interaction utilities.
"""

import webbrowser
import threading
from utils.logger import logger


def open_url(url: str):
    """
    Open a URL in the default browser (non-blocking).

    Args:
        url (str): URL to open.
    """
    try:
        # Run in thread to avoid blocking UI
        thread = threading.Thread(target=webbrowser.open, args=(url,), daemon=True)
        thread.start()
        logger.debug(f"Opening URL: {url}")
    except Exception as e:
        logger.error(f"Failed to open URL {url}: {e}")


def is_valid_url(url: str) -> bool:
    """
    Basic URL validation.

    Args:
        url (str): URL to validate.

    Returns:
        bool: True if URL looks valid.
    """
    return url.startswith(('http://', 'https://'))
