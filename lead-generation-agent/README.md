# Lead Generation Gmail Agent

This agent reads Gmail messages from a specified time window and extracts:
- Sender name
- Sender email
- Date of query (when the sender asked)
- The specific question: "when are they looking to have the seat available for their kid"

## Setup

1. **Install dependencies** (in your virtual environment):

```zsh
pip install -r requirement.txt
```

2. **Google API Credentials**
   - Place your `credentials.json` in this directory (already present if you have used the Gmail API before).

3. **Run the agent:**

```zsh
python main.py
```

## Customization
- To change the time window, edit the `date_from` calculation in `main.py`.
- The extraction logic can be improved by refining the regex in `extract_lead`.

## Output
- Leads are printed to the console. You can modify the script to save them to Excel or CSV as needed.

