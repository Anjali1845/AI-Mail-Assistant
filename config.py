"""
Load settings from a .env file.

Beginners: copy .env.example to .env and fill in your keys.
"""

import os

from dotenv import load_dotenv

# Read variables from .env in this folder
load_dotenv()


def get_env(name: str, default: str = "") -> str:
    """Read one setting from the environment."""
    return os.getenv(name, default).strip()


# --- Required for Gmail ---
COMPOSIO_API_KEY = get_env("COMPOSIO_API_KEY")
COMPOSIO_USER_ID = get_env("COMPOSIO_USER_ID", "default_user")
COMPOSIO_AUTH_CONFIG_ID = get_env("COMPOSIO_AUTH_CONFIG_ID")

# --- Optional (smarter AI text) ---
OPENAI_API_KEY = get_env("OPENAI_API_KEY")


def check_required_keys() -> None:
    """Stop early with a friendly message if Composio key is missing."""
    if not COMPOSIO_API_KEY:
        raise ValueError(
            "Missing COMPOSIO_API_KEY.\n"
            "1) Copy .env.example to .env\n"
            "2) Add your key from https://platform.composio.dev/"
        )
