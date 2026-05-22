"""Small helper functions used by the menu."""

from __future__ import annotations


def print_emails(emails: list[dict]) -> None:
    """Pretty-print a list of emails in the terminal."""
    if not emails:
        print("\nNo emails found.\n")
        return

    print()
    for i, email in enumerate(emails, start=1):
        print(f"{i}. {email.get('subject', '(no subject)')}")
        print(f"   From: {email.get('sender', 'Unknown')}")
        print(f"   Date: {email.get('date', '')}")
        preview = (email.get("preview") or "").replace("\n", " ")
        if len(preview) > 120:
            preview = preview[:117] + "..."
        print(f"   Preview: {preview}")
        print()


def pick_email(emails: list[dict]) -> dict | None:
    """Let the user choose one email by number."""
    if not emails:
        return None

    print_emails(emails)
    choice = input("Enter email number (or press Enter to cancel): ").strip()
    if not choice:
        return None

    try:
        index = int(choice) - 1
        if 0 <= index < len(emails):
            return emails[index]
    except ValueError:
        pass

    print("Invalid choice.")
    return None


def extract_email_address(sender_field: str) -> str:
    """
    Turn 'Name <email@example.com>' into 'email@example.com'.
    If already plain email, return as-is.
    """
    if "<" in sender_field and ">" in sender_field:
        start = sender_field.index("<") + 1
        end = sender_field.index(">")
        return sender_field[start:end].strip()
    return sender_field.strip()
