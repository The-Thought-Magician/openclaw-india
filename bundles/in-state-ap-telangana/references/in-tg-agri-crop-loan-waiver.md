---
name: in-tg-agri-crop-loan-waiver
description: Check Telangana Runa Mafi crop loan waiver eligibility and whether a name is on the village list (Runa Mafi, loan waiver, farmer loan, list).
homepage: https://cm.telangana.gov.in
metadata:
  {
    "openclaw": { "emoji": "📃", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["farmers"],
        "evidence": "https://cm.telangana.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Telangana Runa Mafi status

## When to use

- "Runa mafi list lo na peru undhaa"
- "Mera naam Runa Mafi list mein hai kya?"
- "Am I on the Telangana loan waiver list?"

## What you need

The farmer's name, village, mandal, bank and loan account last four digits. Ask for any that is missing.

## Steps

1. Open https://cm.telangana.gov.in in the OpenClaw browser and find the Runa Mafi page or lists. The lists are published as PDFs by village.
2. Find the user's village or bank list and search it for the name or the last four digits of the account.
3. Read the amount, bank and any remark. If not found, tell the user to ask the bank or the agriculture office.
4. The agriculture department portal timed out when checked; if it fails, say so.
5. If a captcha or OTP appears, stop and ask the user to type it; never guess it. If the page is down, times out or looks different from this description, tell the user, share the link, and ask them to check the official page or try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's details after the task.

## Reply

Answer in the user's language. First line: name found or not found, and the amount if shown. Then the remark and next action.

## Sources

https://cm.telangana.gov.in
