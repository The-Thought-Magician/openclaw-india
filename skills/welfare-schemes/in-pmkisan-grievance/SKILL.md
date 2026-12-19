---
name: in-pmkisan-grievance
description: Draft and track a PM-Kisan complaint with the official helpline and email (PM Kisan complaint, grievance, 155261, 011-24300606).
homepage: https://pmkisan.gov.in/grievance.aspx
metadata:
  {
    "openclaw": { "emoji": "📣", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["farmers"],
        "evidence": "https://www.angelone.in/news/government-schemes/pm-kisan-23rd-instalment-not-received-check-status-fix-ekyc-and-raise-complaint-to-get-2-000-instalment",
        "checked": "2026-12-19",
      },
  }
---

# PM-Kisan complaint

## When to use

- "PM Kisan complaint kaise karein"
- "पीएम किसान की शिकायत कैसे दर्ज करें"
- "Help me write a complaint, my installment is not paid"

## What you need

The registration number or mobile, the problem (not paid, rejected, wrong name or bank) and any status screenshot or SMS. Last four digits only of Aadhaar and account.

## Steps

1. Ask the problem and since when. If the user sends a status screenshot or SMS, read it and note the reason shown.
2. Open https://pmkisan.gov.in/grievance.aspx in the OpenClaw browser and read the grievance options it shows today.
3. Draft a short complaint text: registration number, name, state and district, the issue, and the status or reason read from the document. Show it to the user.
4. Give the official helplines from the entry: 155261 and 011-24300606, and the email pmkisan-ict@gov.in. Tell the user to check the PM-Kisan page for the current numbers before calling.
5. If the user wants it filed online, let the user enter the captcha and OTP themselves, follow the Approval section before submit, and ask them to save the grievance reference.
6. There is no API for this; you cannot check the complaint status on your own.
7. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves; never guess or bypass it.
8. If the portal is down, slow or the page looks different from these steps, do not guess: tell the user, give the official link and ask them to try later or check the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.


## Reply

Answer in the user's language, short, with the key fact first, then the next action.


## Sources

https://pmkisan.gov.in/grievance.aspx
https://www.angelone.in/news/government-schemes/pm-kisan-23rd-instalment-not-received-check-status-fix-ekyc-and-raise-complaint-to-get-2-000-instalment
