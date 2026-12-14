# AI Smart Mail

Preview a short extract from email, with optional Gmail IMAP input and Twilio WhatsApp delivery. The offline demo reads sample.eml and prints the interview time and response deadline.

## Design

Python parses MIME, prefers plain text and falls back to HTML text via Beautiful Soup. The summarizer compares each sentence's TF-IDF vector to the mean vector and returns the two most representative sentences in source order. It uses up to 20,000 body characters and caps each digest at 1,000 characters. No hosted language model is involved.

## Optional live services

Copy .env.example to .env and fill only the variables you need. Keep the file private.

- For Gmail, set GMAIL_ADDRESS and GMAIL_APP_PASSWORD using a Google app password with two-step verification. Your account must allow app passwords and IMAP. Run `python mail.py --gmail` to preview up to five newest unread messages in read-only mode. Repeated runs can show the same messages.
- For Twilio, set TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN. Enter WHATSAPP_FROM (approved sender or sandbox) and WHATSAPP_TO (opted-in recipient) in international format with + and country code, without the whatsapp prefix. Join the sandbox and open a WhatsApp service window by messaging the sender first.
- Run `python mail.py --send` for the sample or `python mail.py --gmail --send` for live mail. Each send requires typing y. A returned SID means submission, not confirmed delivery. Check Twilio logs for status. Charges may apply.

Review the preview for private details and missed deadlines. Sending discloses the subject and extracts to Twilio and WhatsApp. Use only authorized messages and recipients. Tests mock the services.

## Run the demo

Use Python 3.12 from the repository root. On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
python mail.py
```

## Development disclosure

OpenAI Codex generated the implementation, synthetic example, tests and documentation from a user-provided project brief and ran local tests. No production deployment or real customer results are claimed.

[Interview practice in Hinglish](INTERVIEW.md)
