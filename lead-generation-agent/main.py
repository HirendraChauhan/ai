from gmail_reader import get_emails_since
from datetime import datetime, timedelta
import re
from openpyxl import Workbook

# Extracts the date of query from the email body using regex
# and checks for the question about seat availability

def extract_lead(email):
    # Look for a question about seat availability
    pattern = r"when (?:are|do) (?:you|we|they)? ?(?:looking|plan|want)? ?to have the seat available(?: for their kid| for your child|)?"  # can be improved
    match = re.search(pattern, email["body"], re.IGNORECASE)
    if match:
        # Try to extract a date from the body (very basic)
        date_pattern = r"(\d{1,2}[/-]\d{1,2}[/-]\d{2,4}|\d{4}-\d{2}-\d{2})"
        date_match = re.search(date_pattern, email["body"])
        query_date = date_match.group(0) if date_match else email["date"]
        return {
            "isLead": True,
            "sender_name": email["sender_name"],
            "sender_email": email["sender_email"],
            "date_of_query": query_date,
            "question": match.group(0),
            "subject": email["subject"]
        }
    return None

def save_leads_to_excel(leads, filename="leads.xlsx"):
    wb = Workbook()
    ws = wb.active
    ws.title = "Leads"
    ws.append(["Sender Name", "Sender Email", "Date of Query", "Question", "Subject"])
    for lead in leads:
        ws.append([
            lead.get("sender_name", ""),
            lead.get("sender_email", ""),
            lead.get("date_of_query", ""),
            lead.get("question", ""),
            lead.get("subject", "")
        ])
    wb.save(filename)
    print(f"Leads saved to {filename}")

def main():
    print("Fetching emails...")
    # Define how far back to look (e.g., 3 months)
    date_from = datetime.now() - timedelta(days=90)
    emails = get_emails_since(date_from)
    print(f"Total emails fetched: {len(emails)}")
    leads = []
    for email in emails:
        print("Processing:", email["subject"])
        lead = extract_lead(email)
        if lead and lead.get("isLead"):
            leads.append(lead)
            print(f"Lead found: {lead}")
    print(f"Total leads found: {len(leads)}")
    if leads:
        save_leads_to_excel(leads)
    print("Done.")

if __name__ == "__main__":
    main()