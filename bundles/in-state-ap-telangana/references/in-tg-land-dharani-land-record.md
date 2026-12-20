---
name: in-tg-land-dharani-land-record
description: Look up pahani, ROR-1B, passbook and ownership for a survey number on Bhu Bharati, formerly Dharani (land record, pahani, passbook, survey number)
homepage: https://bhubharati.telangana.gov.in
metadata:
  {
    "openclaw": { "emoji": "🌾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["farmers", "landowners"],
        "evidence": "https://bhubharati.telangana.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Land record lookup (Bhu Bharati, formerly Dharani)

## When to use

- "Survey no 123 Shamshabad pahani chupinchu"
- "my land passbook details"
- "Mere khet ka pahani dikhao"

## What you need

District, mandal, village and survey number.
The user types any captcha.

## Steps

1. Open https://bhubharati.telangana.gov.in (formerly dharani.telangana.gov.in). It has no open API; the search forms are public and use a captcha.
2. Choose the land record or pahani search. Select district, mandal, village and enter the survey number.
3. Ask the user to type the captcha, then read the owner name, extent, and the survey details shown.
4. Read back what is shown. For disputes or corrections, point to the Tahsildar's office and say to check the portal's grievance option; no legal advice.
5. If the page is down, times out or no longer matches these steps, say so, do not guess a result, and give the official link to try again later. If a captcha or OTP appears, ask the user to type it or send it in chat for this one use.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep owner names or survey details after the task.

## Reply

Reply in the user's language, short, with the key fact first, then the next action.
Owner and extent first, then the next action.

## Sources

https://bhubharati.telangana.gov.in
