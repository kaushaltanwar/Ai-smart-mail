import argparse
import imaplib
import os
import re
from email import policy
from email.parser import BytesParser
from pathlib import Path

from bs4 import BeautifulSoup
from dotenv import load_dotenv
from sklearn.feature_extraction.text import TfidfVectorizer
from twilio.rest import Client


def config(key):
    value = os.getenv(key)
    if not value:
        raise SystemExit(f"Set {key} in .env")
    return value


def summarize(text):
    sentences = re.split(r"(?<=[.!?])\s+", " ".join(text.split()))
    if len(sentences) <= 2:
        return " ".join(sentences)
    try:
        matrix = TfidfVectorizer(stop_words="english").fit_transform(sentences)
    except ValueError:
        return " ".join(sentences[:2])
    # Rank sentences by similarity to all sentences, then restore reading order.
    scores = matrix @ matrix.mean(axis=0).A1
    best = sorted(range(len(sentences)), key=lambda i: -scores[i])[:2]
    return " ".join(sentences[i] for i in sorted(best))


def digest(raw):
    message = BytesParser(policy=policy.default).parsebytes(raw)
    part = message.get_body(preferencelist=("plain", "html"))
    if not part:
        return None
    body = part.get_content()
    if part.get_content_type() == "text/html":
        body = BeautifulSoup(body, "html.parser").get_text(" ", strip=True)
    subject = message.get("Subject", "(no subject)")
    return f"{subject}\n{summarize(body[:20000])}"[:1000] if body.strip() else None


def unread():
    with imaplib.IMAP4_SSL("imap.gmail.com", timeout=30) as inbox:
        inbox.login(config("GMAIL_ADDRESS"), config("GMAIL_APP_PASSWORD"))
        if inbox.select("INBOX", readonly=True)[0] != "OK":
            raise RuntimeError("Inbox unavailable")
        status, data = inbox.uid("search", None, "UNSEEN")
        if status != "OK":
            raise RuntimeError("Search failed")
        for uid in reversed(data[0].split()[-5:]):
            status, rows = inbox.uid("fetch", uid, "(BODY.PEEK[])")
            if status == "OK" and rows and isinstance(rows[0], tuple):
                yield rows[0][1]


def send(text):
    client = Client(config("TWILIO_ACCOUNT_SID"), config("TWILIO_AUTH_TOKEN"))
    return client.messages.create(body=text, from_="whatsapp:" + config("WHATSAPP_FROM"),
                                  to="whatsapp:" + config("WHATSAPP_TO")).sid


def main():
    load_dotenv()
    parser = argparse.ArgumentParser()
    parser.add_argument("--gmail", action="store_true", help="Read up to five unread messages")
    parser.add_argument("--send", action="store_true", help="Offer WhatsApp delivery after preview")
    args = parser.parse_args()
    messages = unread() if args.gmail else [Path("sample.eml").read_bytes()]
    for raw in messages:
        text = digest(raw)
        if text:
            print(text)
            if args.send and input("Send this summary to WhatsApp? [y/N] ").lower() == "y":
                print("Submitted", send(text))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        raise SystemExit(f"{type(exc).__name__}. Check connectivity and service settings.") from None
