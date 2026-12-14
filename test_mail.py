from unittest.mock import patch
from mail import digest, send, unread, summarize


def test_html():
    assert digest(b"Content-Type: text/html\n\n<b>Hello</b>").endswith("Hello")


def test_summary():
    assert summarize("Interview Friday. Confirm interview. Thanks.") == "Interview Friday. Confirm interview."


@patch("mail.config", return_value="+10000000000")
@patch("mail.Client")
def test_delivery(client, config):
    send("demo")
    assert client.return_value.messages.create.call_args.kwargs == dict(
        body="demo", from_="whatsapp:+10000000000", to="whatsapp:+10000000000")


@patch("mail.config", return_value="fake")
@patch("mail.imaplib.IMAP4_SSL")
def test_readonly(connect, config):
    box = connect.return_value.__enter__.return_value
    box.select.return_value = ("OK", [])
    box.uid.side_effect = [("OK", [b"9"]), ("OK", [(b"header", b"raw")])]
    assert list(unread()) == [b"raw"]
    box.select.assert_called_once_with("INBOX", readonly=True)
    box.uid.assert_called_with("fetch", b"9", "(BODY.PEEK[])")
