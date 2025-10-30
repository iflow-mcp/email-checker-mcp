import logging
import sys
import os
from mcp.server.fastmcp import FastMCP

# Add the parent directory to sys.path to enable absolute imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from email_checker.email_validator import EmailValidatorAPI

# Set up logging
logger = logging.getLogger(__name__)

# Initialize FastMCP server and API client
mcp = FastMCP("email-checker")
api = EmailValidatorAPI()

@mcp.tool()
async def verify_email(email: str) -> str:
    """
    Verify an email address using the 2ip.me API.

    Args:
        email (str): The email address to verify

    Returns:
        str: "true" or "false" indicating if the email is valid
    """
    return await api.verify_email(email)