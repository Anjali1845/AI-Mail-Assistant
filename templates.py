"""
Ready-made email templates for internship requests.
"""


def internship_request_email(
    company_name: str,
    your_name: str,
    your_college: str,
    your_skills: str,
    duration: str = "2-3 months",
) -> str:
    """
    Build a polite internship request email.

    Example:
        print(internship_request_email(
            company_name="Acme Tech",
            your_name="Moka Anjali",
            your_college="GNITS",
            your_skills="Python, React, and basic ML",
        ))
    """
    subject = f"Internship Application - {your_name} ({your_college})"

    body = f"""Dear Hiring Team at {company_name},

I hope you are doing well. My name is {your_name}, and I am a student at {your_college}.
I am writing to express my interest in a {duration} internship opportunity at {company_name}.

I have been building projects with {your_skills}, and I am eager to contribute to real-world
work while learning from your team. I am motivated, quick to learn, and comfortable collaborating
on technical tasks.

I have attached my resume for your review. I would be grateful for the chance to discuss how I
can support your team this season.

Thank you for your time and consideration.

Best regards,
{your_name}
{your_college}
"""

    return f"Subject: {subject}\n\n{body}"


def follow_up_internship_email(company_name: str, your_name: str, days_ago: int = 7) -> str:
    """Short follow-up after sending an internship application."""
    subject = f"Follow-up: Internship Application - {your_name}"

    body = f"""Dear Hiring Team at {company_name},

I hope this message finds you well. I had applied for an internship about {days_ago} days ago
and wanted to kindly follow up on my application.

I remain very interested in contributing to {company_name} and would appreciate any update
when convenient.

Thank you again for your time.

Best regards,
{your_name}
"""

    return f"Subject: {subject}\n\n{body}"
