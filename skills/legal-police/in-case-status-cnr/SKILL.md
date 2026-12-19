---
name: in-case-status-cnr
description: Look up a court case's status, next hearing date and stage from a CNR number on eCourts (CNR, case status, next hearing, tareekh)
homepage: https://services.ecourts.gov.in/ecourtindia_v6/
metadata:
  {
    "openclaw": { "emoji": "🔎", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "legal-police",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "farmers", "litigants", "shopkeepers"],
        "evidence": "https://www.drishtiias.com/daily-updates/daily-news-analysis/digital-transformation-of-indian-judiciary/print_manually",
        "checked": "2026-12-19",
      },
  }
---

# Case status by CNR

## When to use

- "Mera case ka status batao CNR MHDB010012342020"
- "What is the next hearing date of my case?"
- "Meri agli tareekh kab hai?"

## What you need

The 16-character CNR number from the case slip, notice or order. If the user does not have it, offer `in-case-status-case-number` or `in-case-status-party-name`. The user must be present for the captcha.

## Steps

1. Open the browser on the user's machine at https://services.ecourts.gov.in/ecourtindia_v6/ and choose Case Status, then CNR Number.
2. Type the CNR exactly as given, with no spaces. Say it back to the user first.
3. If a captcha shows, ask the user to type it, or to send it in chat for this one use; never try to bypass it. Press search only after the user confirms.
4. Read from the result: case type and number, parties, filing and registration dates, current stage, next hearing date, court name and judge, and the latest orders.
5. If the portal says the record is not found, check the CNR for a typo, then try the case number route.
6. If the portal is down or slow, say so, give the link and ask the user to try later. If the page layout has changed, describe what you see and ask the user to confirm before you go on. The official app also needs a captcha and there is no open API, so do not use other sites.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Keep only what the user asks you to remember. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Put the next hearing date and stage first, with the court name.

## Sources

https://services.ecourts.gov.in/ecourtindia_v6/
