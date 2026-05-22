"""
One-time Gmail setup for beginners.

Run: python setup_gmail.py

This opens a link where you sign in to Gmail through Composio
(the same service that powers Gmail MCP in Cursor).
"""

import webbrowser

from gmail_service import connect_gmail


def main() -> None:
    print("AI Mail Assistant - Gmail Setup")
    print("-" * 40)

    try:
        url = connect_gmail()
    except ValueError as error:
        print(f"\nSetup error:\n{error}\n")
        return

    print("\n1) Opening your browser to connect Gmail...")
    print(f"2) If it does not open, copy this URL:\n\n   {url}\n")
    webbrowser.open(url)

    print("3) After you approve access, return here and run: python main.py\n")


if __name__ == "__main__":
    main()
