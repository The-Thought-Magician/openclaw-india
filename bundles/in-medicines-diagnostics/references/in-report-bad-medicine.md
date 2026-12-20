---
name: in-report-bad-medicine
description: Draft a complaint about a substandard or spurious medicine to the state drug controller or CDSCO (nakli dawai, drug complaint, CDSCO)
homepage: https://cdsco.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🚨",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "medicines-diagnostics",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "everyone"
      ],
      "evidence": "https://cdsco.gov.in/opencms/opencms/en/Latest-Alerts",
      "checked": "2026-12-19"
    }
  }
---

# Report a bad or fake medicine

## When to use

- "Dawai khane ke baad reaction hua, kahan report karun"
- "This tablet looks fake, how do I complain?"
- "Nakli dawai ki shikayat kaise karun"

## What you need

Medicine name, manufacturer, batch number, manufacturing and expiry dates, where and when it was bought, a bill photo and strip photos, and what went wrong. If there was a health reaction, also the details for an adverse-reaction report.

## Steps

1. Collect the details above and ask the user to keep the strip and bill safe.
2. Draft a short complaint in plain words with every detail and attach-list of photos.
3. For a health reaction, also draft a PvPI report and point to the `in-report-adverse-drug-reaction` skill.
4. Open https://cdsco.gov.in in the OpenClaw browser and look for the complaint or contact route. The state drug controller of the user's state is the other route; ask which state and check the state's official page.
5. If a captcha or OTP appears, ask the user to complete it. If the page is down or changed, hand the user the draft text and the link to send themselves.
6. Show the final complaint and wait for approval before sending or submitting anything.
7. Check the CDSCO Latest Alerts page https://cdsco.gov.in/opencms/opencms/en/Latest-Alerts to see whether the batch is already listed.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep medical reports, photos or ID numbers after the task unless the user asks. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short. Give the key fact first, then the next action. This is not medical advice; for any decision, point to the doctor or the official helpline on the linked page.

## Sources

https://cdsco.gov.in
https://cdsco.gov.in/opencms/opencms/en/Latest-Alerts
