---
name: in-bihar-police-fir-status
description: View a Bihar FIR copy and complaint status by district and FIR number (FIR copy download, shikayat status, Bihar police).
homepage: https://biharpolice.bihar.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚔", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["citizens", "shopkeepers", "women"],
        "evidence": "https://patnapress.com/?p=36676",
        "checked": "2026-12-19",
      },
  }
---

# Check Bihar FIR / complaint status

## When to use

- "FIR ki copy download karni hai"
- "meri shikayat ka status"
- "Meri shikayat ka status batao"

## What you need

District, police station, FIR number and year, or the complaint reference.
If something is missing, ask for it before starting.

## Steps

1. Open https://biharpolice.bihar.gov.in and find the citizen services section for FIR or case status.
2. Select district and police station, then enter FIR number and year. Ask the user to type the captcha.
3. Read the FIR date, sections and status shown. For a FIR copy, tell the user to download it and send it to you to read.
4. If the FIR is not found, say it may not be uploaded yet and suggest asking at the police station.
5. Do not give legal advice; for decisions, point to a lawyer or the legal-aid authority.
6. If the page is down, times out or looks different from these steps, do not guess another address: say so, read what the page shows, and ask the user to try later or check the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or passwords, in memory or files; show only the last four digits back.
Keep only what the user asks you to remember, such as an application number.

## Reply

Answer in the user's language, short.
First line: the key fact (status, amount, due date or eligibility).
Then the next action. If you are unsure of a detail, say to check the official page linked below.

## Sources

https://biharpolice.bihar.gov.in
