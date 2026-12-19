---
name: in-bihar-pension
description: Check Bihar social security pension status and what to do when payment stops (vridha pension, widow, disability pension).
homepage: https://sspmis.bihar.gov.in
metadata:
  {
    "openclaw": { "emoji": "👵", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["disabled", "elders", "widows"],
        "evidence": "https://patnapress.com/?p=36676",
        "checked": "2026-12-19",
      },
  }
---

# Bihar social security pension status

## When to use

- "vridha pension nahi aaya"
- "pension status check"
- "Check my old age pension status in Bihar"

## What you need

The beneficiary's name, district, and the application or pension ID. Show only the last four digits of any bank or Aadhaar number.
If something is missing, ask for it before starting.

## Steps

1. Open https://sspmis.bihar.gov.in. The linked source did not respond in one check; if it fails say so and ask the user to retry later.
2. Find the beneficiary or payment status option. Select district and enter the ID the user gave. Ask the user to type any captcha.
3. Read the status: approved, rejected, pending, and last payment month if shown.
4. If payment stopped, read the stated reason. Common reasons to check are life certificate, bank account or Aadhaar linking; tell the user to confirm with the block or ward office.
5. Do not promise when payment will resume.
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

https://sspmis.bihar.gov.in
