import base64
from datetime import datetime, timedelta
import re

from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

import os

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']


def authenticate():
    creds = None

    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json",
                SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def parse_sender(sender_header):
    # Example: 'John Doe <john@example.com>'
    match = re.match(r"(.+?)\s*<(.+?)>", sender_header)
    if match:
        name, email = match.groups()
        return name.strip(), email.strip()
    return '', sender_header.strip()


def get_emails_since(date_from):
    """
    Fetch emails since a specific date (YYYY/MM/DD).
    Returns list of dicts with subject, sender_name, sender_email, date, body.
    """
    service = authenticate()
    query = f"after:{date_from.strftime('%Y/%m/%d')}"
    results = service.users().messages().list(
        userId="me",
        q=query
    ).execute()
    messages = results.get("messages", [])
    emails = []
    for message in messages:
        msg = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="full"
        ).execute()
        payload = msg["payload"]
        headers = payload.get("headers", [])
        subject = ""
        sender = ""
        date_str = ""
        for header in headers:
            if header["name"] == "Subject":
                subject = header["value"]
            if header["name"] == "From":
                sender = header["value"]
            if header["name"] == "Date":
                date_str = header["value"]
        sender_name, sender_email = parse_sender(sender)
        # Parse date
        try:
            email_date = datetime.strptime(date_str[:25], "%a, %d %b %Y %H:%M:%S")
        except Exception:
            email_date = date_str
        body = ""
        if "parts" in payload:
            for part in payload["parts"]:
                if part["mimeType"] == "text/plain":
                    body = base64.urlsafe_b64decode(
                        part["body"]["data"]
                    ).decode("utf-8", errors="ignore")
        else:
            if "data" in payload["body"]:
                body = base64.urlsafe_b64decode(
                    payload["body"]["data"]
                ).decode("utf-8", errors="ignore")
        emails.append({
            "subject": subject,
            "sender_name": sender_name,
            "sender_email": sender_email,
            "date": email_date,
            "body": body
        })

    return emails