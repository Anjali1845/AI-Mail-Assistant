"""
AI Mail Assistant - beginner-friendly Gmail helper.

Uses Composio Gmail tools (same as Gmail MCP in Cursor).

Run:
    python main.py
"""

from __future__ import annotations

import gmail_service
import templates
from ai_features import (
    find_recruiter_emails,
    generate_professional_reply,
    summarize_email,
    summarize_many,
)
from utils import extract_email_address, pick_email, print_emails


def menu() -> None:
    print("\n" + "=" * 50)
    print("  AI Mail Assistant (Gmail + Composio)")
    print("=" * 50)
    print("1. Read unread emails")
    print("2. Summarize unread emails")
    print("3. Generate a professional reply")
    print("4. Find important recruiter emails")
    print("5. Draft an internship request email")
    print("6. Save reply as Gmail draft")
    print("0. Exit")
    print("-" * 50)


def read_unread() -> list[dict]:
    count = input("How many unread emails? (default 10): ").strip() or "10"
    try:
        max_results = max(1, min(50, int(count)))
    except ValueError:
        max_results = 10

    print("\nFetching unread emails...")
    emails = gmail_service.fetch_unread_emails(max_results=max_results)
    print_emails(emails)
    return emails


def summarize_unread() -> None:
    emails = read_unread()
    if not emails:
        return
    print("\n--- Summaries ---\n")
    print(summarize_many(emails))


def generate_reply() -> None:
    emails = read_unread()
    email = pick_email(emails)
    if not email:
        return

    print("\nTone: 1=polite  2=brief  3=enthusiastic")
    tone_choice = input("Choose tone (default 1): ").strip() or "1"
    tone_map = {"1": "polite", "2": "brief", "3": "enthusiastic"}
    tone = tone_map.get(tone_choice, "polite")

    reply = generate_professional_reply(email, tone=tone)
    print("\n--- Suggested Reply ---\n")
    print(reply)
    print()


def show_recruiter_emails() -> None:
    count = input("Scan how many unread emails? (default 25): ").strip() or "25"
    try:
        max_results = max(1, min(50, int(count)))
    except ValueError:
        max_results = 25

    print("\nScanning for recruiter / job emails...")
    emails = gmail_service.fetch_unread_emails(max_results=max_results)
    recruiter_emails = find_recruiter_emails(emails)

    if not recruiter_emails:
        print("\nNo obvious recruiter emails found in this batch.")
        print("Tip: increase the scan count or check Promotions tab in Gmail.\n")
        return

    print(f"\nFound {len(recruiter_emails)} possible recruiter email(s):\n")
    print_emails(recruiter_emails)

    show_summary = input("Summarize these recruiter emails? (y/n): ").strip().lower()
    if show_summary == "y":
        print("\n--- Recruiter Email Summaries ---\n")
        print(summarize_many(recruiter_emails))


def draft_internship_email() -> None:
    print("\n--- Internship Email Builder ---\n")
    company = input("Company name: ").strip() or "Company"
    name = input("Your full name: ").strip() or "Your Name"
    college = input("Your college: ").strip() or "Your College"
    skills = input("Your skills (comma-separated): ").strip() or "Python, teamwork"
    duration = input("Duration (default 2-3 months): ").strip() or "2-3 months"

    email_text = templates.internship_request_email(
        company_name=company,
        your_name=name,
        your_college=college,
        your_skills=skills,
        duration=duration,
    )

    print("\n--- Draft Email ---\n")
    print(email_text)

    follow = input("\nAlso show a follow-up template? (y/n): ").strip().lower()
    if follow == "y":
        days = input("Days since application (default 7): ").strip() or "7"
        try:
            days_int = int(days)
        except ValueError:
            days_int = 7
        print("\n--- Follow-up Draft ---\n")
        print(templates.follow_up_internship_email(company, name, days_int))


def save_reply_draft() -> None:
    emails = read_unread()
    email = pick_email(emails)
    if not email:
        return

    reply = generate_professional_reply(email, tone="polite")

    # Try to split "Subject: ..." from body
    subject = f"Re: {email.get('subject', '')}"
    body = reply
    if reply.lower().startswith("subject:"):
        lines = reply.split("\n", 1)
        subject = lines[0].replace("Subject:", "", 1).strip()
        body = lines[1].strip() if len(lines) > 1 else ""

    to_address = input(
        f"Send draft to (detected: {extract_email_address(email.get('sender', ''))}): "
    ).strip()
    if not to_address:
        to_address = extract_email_address(email.get("sender", ""))

    if not to_address or "@" not in to_address:
        print("Need a valid email address to save a draft.")
        return

    print("\nSaving draft to Gmail...")
    result = gmail_service.save_draft(to_address, subject, body)
    print("Draft saved!")
    print(f"Details: {result}\n")


def main() -> None:
    print("Welcome! Make sure you ran setup_gmail.py once and filled in .env")

    while True:
        menu()
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                read_unread()
            elif choice == "2":
                summarize_unread()
            elif choice == "3":
                generate_reply()
            elif choice == "4":
                show_recruiter_emails()
            elif choice == "5":
                draft_internship_email()
            elif choice == "6":
                save_reply_draft()
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Please pick a number from the menu.")
        except ValueError as error:
            print(f"\nConfiguration error:\n{error}\n")
        except Exception as error:
            print(f"\nSomething went wrong:\n{error}\n")
            print("Tip: run python setup_gmail.py if Gmail is not connected yet.\n")


if __name__ == "__main__":
    main()
