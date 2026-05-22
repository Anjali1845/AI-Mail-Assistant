"""
AI helpers: summarize, reply, find recruiter mail.

Works WITHOUT OpenAI (simple rules).
If OPENAI_API_KEY is set, uses GPT for nicer text.
"""

from __future__ import annotations

import re
from typing import Iterable

import config

# Words that often appear in recruiter / job emails
RECRUITER_KEYWORDS = [
    "recruiter",
    "recruitment",
    "hiring",
    "job opportunity",
    "job alert",
    "careers",
    "talent",
    "human resources",
    "hr team",
    "interview",
    "internship",
    "campus hiring",
    "placement",
    "open role",
    "we are hiring",
    "apply now",
    "linkedin job",
]

# Domains / senders that are usually NOT personal recruiters
NOISE_SENDERS = [
    "noreply",
    "no-reply",
    "donotreply",
    "notifications",
    "mailer",
    "newsletter",
]


def _clean_text(text: str, max_len: int = 400) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    if len(text) > max_len:
        return text[: max_len - 3] + "..."
    return text


def summarize_email(email: dict) -> str:
    """Short summary of one email."""
    subject = email.get("subject", "")
    sender = email.get("sender", "")
    preview = _clean_text(email.get("preview", ""), 500)

    # Optional: ask OpenAI for a nicer summary
    if config.OPENAI_API_KEY:
        ai_summary = _openai_summarize(subject, sender, preview)
        if ai_summary:
            return ai_summary

    # Simple fallback (no API cost)
    return (
        f"From: {sender}\n"
        f"Subject: {subject}\n"
        f"Summary: {_clean_text(preview, 200)}"
    )


def summarize_many(emails: list[dict]) -> str:
    """Summarize a batch of emails for the menu."""
    if not emails:
        return "No emails to summarize."

    lines = [f"--- Email {i + 1} ---\n{summarize_email(e)}" for i, e in enumerate(emails)]
    return "\n\n".join(lines)


def generate_professional_reply(email: dict, tone: str = "polite") -> str:
    """
    Draft a professional reply to one email.
    tone: polite | brief | enthusiastic
    """
    subject = email.get("subject", "")
    sender = email.get("sender", "")
    preview = email.get("preview", "")

    if config.OPENAI_API_KEY:
        ai_reply = _openai_reply(subject, sender, preview, tone)
        if ai_reply:
            return ai_reply

    # Template fallback
    greeting = "Hello,"
    if "<" in sender:
        name_part = sender.split("<")[0].strip()
        if name_part:
            greeting = f"Hello {name_part.split()[0]},"

    closings = {
        "polite": "Thank you for your time.\n\nBest regards,\n[Your Name]",
        "brief": "Thanks,\n[Your Name]",
        "enthusiastic": "Looking forward to hearing from you!\n\nBest,\n[Your Name]",
    }
    closing = closings.get(tone, closings["polite"])

    re_subject = subject if subject.lower().startswith("re:") else f"Re: {subject}"

    body = (
        f"{greeting}\n\n"
        f"Thank you for your email regarding \"{subject}\". "
        f"I have read your message and will get back to you shortly.\n\n"
        f"{closing}"
    )
    return f"Subject: {re_subject}\n\n{body}"


def is_recruiter_email(email: dict) -> bool:
    """Guess if an email is from a recruiter or about jobs."""
    blob = " ".join(
        [
            email.get("subject", ""),
            email.get("sender", ""),
            email.get("preview", ""),
        ]
    ).lower()

    sender = email.get("sender", "").lower()
    if any(noise in sender for noise in NOISE_SENDERS):
        # Still allow if strong job keywords in subject
        if not any(k in blob for k in ["recruiter", "hiring", "interview", "internship"]):
            return False

    return any(keyword in blob for keyword in RECRUITER_KEYWORDS)


def find_recruiter_emails(emails: Iterable[dict]) -> list[dict]:
    """Return only emails that look recruiter-related."""
    return [e for e in emails if is_recruiter_email(e)]


def _openai_summarize(subject: str, sender: str, preview: str) -> str:
    try:
        from openai import OpenAI

        client = OpenAI(api_key=config.OPENAI_API_KEY)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "Summarize emails in 2-3 short sentences for a student.",
                },
                {
                    "role": "user",
                    "content": f"From: {sender}\nSubject: {subject}\nBody: {preview}",
                },
            ],
            max_tokens=120,
        )
        return response.choices[0].message.content.strip()
    except Exception:
        return ""


def _openai_reply(subject: str, sender: str, preview: str, tone: str) -> str:
    try:
        from openai import OpenAI

        client = OpenAI(api_key=config.OPENAI_API_KEY)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        f"Write a professional email reply. Tone: {tone}. "
                        "Include Subject line and body. Keep it under 150 words."
                    ),
                },
                {
                    "role": "user",
                    "content": f"From: {sender}\nSubject: {subject}\nBody: {preview}",
                },
            ],
            max_tokens=250,
        )
        return response.choices[0].message.content.strip()
    except Exception:
        return ""
