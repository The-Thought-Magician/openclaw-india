---
name: in-family-health-vault
description: Keep and fetch reports and prescriptions per family member in local storage the user controls (papa ki report, family health records, prescription folder).
homepage: https://phr.abdm.gov.in
metadata:
  {
    "openclaw": { "emoji": "🗄️" },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["elders", "families"],
        "evidence": "https://newindiasamachar.pib.gov.in/WriteReadData/flipbook/2025/Aug/1st/English/files/basic-html/page31.html",
        "checked": "2026-12-19",
      },
  }
---

# Family health folder

## When to use

- "Papa ki purani report dikhao"
- "Save mummy's thyroid report in her folder"
- "Show all prescriptions for my son"

## What you need

Which family member (a name or label the user picks), the document (photo or PDF) to save, and a date and short label. To fetch, the member and what the user wants to see.

## Steps

1. Create a folder per family member by the label the user chooses, for example "Papa". Do not use ID numbers as names.
2. To save, store the file the user sends with date, type (lab report, prescription, bill, discharge) and a one-line note. Confirm back what you saved.
3. To fetch, search by member, type or date and show the matches with dates. Open the file the user picks.
4. Do not mix members. If two members share a name, ask which one.
5. Tell the user the files live only in the assistant's local storage and should be backed up by the user. For records linked to ABHA, point to `in-abha-fetch-report`.
6. To delete a file, ask for a yes in chat first.

## Privacy

Never store full Aadhaar, PAN, bank or card numbers, or the ABHA number, in notes or file names; show only the last four digits. Save only what the user asks to save.

## Reply

Reply in the user's language. First line: what was saved or found, and for whom. Then the list and the next action.

## Sources

https://newindiasamachar.pib.gov.in/WriteReadData/flipbook/2025/Aug/1st/English/files/basic-html/page31.html
https://phr.abdm.gov.in
