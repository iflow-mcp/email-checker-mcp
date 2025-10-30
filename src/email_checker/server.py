import logging
import asyncio
import sys
import os

# Add the parent directory to sys.path to enable absolute imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from email_checker.tools import mcp

# Set up logging
logger = logging.getLogger(__name__)

def main():
    """Entry point for the email validation service."""
    logger.info("Starting Email Validation server")
    try:
        mcp.run(transport='stdio')
        logger.info("Server initialized successfully")
    except Exception as e:
        logger.error(f"Server error occurred: {str(e)}", exc_info=True)
        raise

if __name__ == "__main__":
    main()