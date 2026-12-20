---
name: in-case-status-party-name
description: Find a court case by party name, year and court on eCourts when the CNR is unknown (party name search, case status, litigant name)
homepage: https://services.ecourts.gov.in/ecourtindia_v6/
metadata:
  {
    "openclaw": { "emoji": "👥", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "legal-police",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["families", "litigants"],
        "evidence": "https://www.drishtiias.com/daily-updates/daily-news-analysis/digital-transformation-of-indian-judiciary/print_manually",
        "checked": "2026-12-19",
      },
  }
---

# Find case by party name

## When to use

- "Ramesh Kumar vs State 2022 Pune court case dhundo"
- "Find the case filed by Sita Devi in 2019 in Jaipur"
- "Mere pita ke naam se case dhundo"

## What you need

State, district, court complex, the party name, the year, and whether the case is civil or criminal. The user must be present for the captcha. Names can be spelt many ways, so ask for alternatives.

## Steps

1. Open the browser on the user's machine at https://services.ecourts.gov.in/ecourtindia_v6/ and choose Case Status, then Party Name.
2. Select state, district and court complex, then type the party name and the year; set the status filter as the user wants (pending, disposed or both).
3. If a captcha shows, ask the user to type it, or to send it in chat for this one use; never try to bypass it. Press search only after the user confirms.
4. From the list of matches, show party names, case number, year and court. Ask the user which one is theirs; do not guess among similar names.
5. Open the chosen case and read stage and next hearing date. Offer to look it up again by CNR for later.
6. If there are no matches, try a shorter name, the other spelling or another court complex.
7. If the portal is down or slow, say so, give the link and ask the user to try later. If the page layout has changed, describe what you see and ask the user to confirm before you go on.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Keep only what the user asks you to remember. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first, then the next action. Say plainly that this is an explanation of the official process, not legal advice, and point to a lawyer or the District Legal Services Authority for decisions.

## Sources

https://services.ecourts.gov.in/ecourtindia_v6/
