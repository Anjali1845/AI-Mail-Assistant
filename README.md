# AI Mail Assistant

A **beginner-friendly** Python project that reads Gmail and helps you:

1. Read unread emails  
2. Summarize emails  
3. Generate professional replies  
4. Detect recruiter / job emails  
5. Draft internship request emails  

It uses **Composio Gmail tools** — the same Gmail integration that powers **Gmail MCP** in Cursor.

---

## What you need

- Python 3.10+  
- A free [Composio](https://platform.composio.dev/) account  
- Gmail connected once through Composio  

Optional: [OpenAI API key](https://platform.openai.com/) for smarter summaries (the app works without it).

---

## Quick start (5 steps)

### 1. Open this folder in Terminal

```bash
cd ~/Desktop/ai-mail-assistant
```

### 2. Create a virtual environment (recommended)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Copy settings file

```bash
cp .env.example .env
```

Edit `.env`:

| Variable | Where to get it |
|----------|-----------------|
| `COMPOSIO_API_KEY` | Composio dashboard → API Keys |
| `COMPOSIO_USER_ID` | Any name you like (e.g. `moka_gmail`) |
| `COMPOSIO_AUTH_CONFIG_ID` | Composio → Auth Configs → create **Gmail** → copy ID |
| `OPENAI_API_KEY` | Optional |

### 4. Connect Gmail (one time)

```bash
python setup_gmail.py
```

Sign in when the browser opens.

### 5. Run the assistant

```bash
python main.py
```

---

## Project structure

```
ai-mail-assistant/
├── main.py           # Menu you run every day
├── setup_gmail.py    # One-time Gmail login
├── gmail_service.py  # Fetch emails & save drafts (Composio)
├── ai_features.py    # Summaries, replies, recruiter detection
├── templates.py      # Internship email templates
├── config.py         # Reads .env file
├── utils.py          # Print & pick emails
├── requirements.txt
└── .env.example
```

---

## How each feature works

| Feature | File | How |
|---------|------|-----|
| Read unread | `gmail_service.py` | `GMAIL_FETCH_EMAILS` with `is:unread` |
| Summarize | `ai_features.py` | Simple text summary, or OpenAI if key is set |
| Professional reply | `ai_features.py` | Template or OpenAI |
| Recruiter emails | `ai_features.py` | Keyword search (hiring, interview, etc.) |
| Internship draft | `templates.py` | Fill-in-the-blank email |
| Save draft | `gmail_service.py` | `GMAIL_CREATE_EMAIL_DRAFT` |

---

## Gmail MCP in Cursor vs this project

| | Gmail MCP (Cursor) | This project |
|--|-------------------|--------------|
| Where it runs | Inside Cursor chat | Your Terminal / Python |
| Gmail access | Composio | Composio (same tools) |
| Best for | Chat with the AI agent | Learning Python + daily menu |

If Gmail already works in Cursor, you still need **your own** `COMPOSIO_API_KEY` in `.env` for this script.

---

## Troubleshooting

**"Missing COMPOSIO_API_KEY"**  
→ Copy `.env.example` to `.env` and add your key.

**"Missing COMPOSIO_AUTH_CONFIG_ID"**  
→ Create a Gmail auth config on Composio and paste the ID.

**Empty email list**  
→ Run `python setup_gmail.py` again and approve Gmail access.

**Want smarter summaries**  
→ Add `OPENAI_API_KEY` to `.env`.

---

## License

Free to use for learning and personal projects.
