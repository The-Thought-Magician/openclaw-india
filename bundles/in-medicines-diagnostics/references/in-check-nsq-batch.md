---
name: in-check-nsq-batch
description: Check a medicine name and batch against CDSCO Not of Standard Quality and spurious drug alert lists (NSQ, batch number, ghatiya dawai, CDSCO alert).
homepage: https://cdsco.gov.in/opencms/opencms/en/Latest-Alerts
metadata:
  {
    "openclaw": { "emoji": "⚠️" },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["everyone", "parents", "elders"],
        "evidence": "https://cdsco.gov.in/opencms/opencms/en/Latest-Alerts",
        "checked": "2026-12-19",
      },
  }
---

# Is my batch flagged as substandard?

## When to use

- "Mere Telma ka batch NSQ list mein hai?"
- "Is batch number AB1234 of this paracetamol in the CDSCO alert?"
- "Dawai ka batch kharab to nahi, check karo"

## What you need

The medicine brand and generic name, the batch number and manufacturer from the strip, and the month of manufacture or expiry. A photo of the strip helps.

## Steps

1. Ask the user to open or send the monthly CDSCO NSQ alert PDFs from https://cdsco.gov.in/opencms/opencms/en/Latest-Alerts. The page lists "CDSCO NSQ Alert", "State NSQ Alert" and "List of spurious drugs" by month. Read any PDF the user sends.
2. If you can fetch the page, find the months since the medicine was made and open each PDF. There is no API.
3. Search each list for the medicine name and then the batch number. Match the batch exactly, with the manufacturer.
4. Say clearly that central and state lists differ and that the lists on the page may not be current; the newest entries seen in the last check were from 2025.
5. If a match is found, give the list name, month, reason and tell the user to stop using that batch and ask the chemist or doctor. If none is found, say "not found in the lists checked" and not "safe".
6. If the page is down or does not load, say so, ask the user to try again later and do not guess. If the page layout has changed and a field named here is missing, tell the user and point to the linked official page instead of guessing.
7. Do not give a diagnosis, dose or treatment decision. Explain what the document or official guidance says and send the user to a doctor or pharmacist for decisions.

## Privacy

Do not keep the user's bills or prescription.

## Reply

Reply in the user's language. First line: found or not found, and in which list. Then the next action.

## Sources

https://cdsco.gov.in/opencms/opencms/en/Latest-Alerts
