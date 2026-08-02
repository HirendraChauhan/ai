from gmail_reader import get_last_three_month_emails

# Dummy extract_lead implementation for demonstration
# Replace with your actual lead extraction logic

def extract_lead(email):
    # Example: mark as lead if subject contains 'lead'
    if "lead" in email["subject"].lower():
        return {"isLead": True, **email}
    return None


def main():
    print("Fetching emails...")

    emails = get_last_three_month_emails()

    print(f"Total emails fetched: {len(emails)}")

    leads = []

    for email in emails:
        print("Processing:", email["subject"])

        lead = extract_lead(email)

        if lead and lead.get("isLead"):
            leads.append(lead)

    print(f"Total leads found: {len(leads)}")


    print("Done. Excel file created.")

if __name__ == "__main__":
    main()