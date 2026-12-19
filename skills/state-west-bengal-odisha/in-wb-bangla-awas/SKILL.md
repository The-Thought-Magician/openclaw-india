---
name: in-wb-bangla-awas
description: Check Banglar Bari housing beneficiary list and instalment status in West Bengal (Banglar Bari, awas list, Bangla Awas, ghar).
homepage: https://wb.gov.in
metadata:
  {
    "openclaw": {
      "emoji": "🏠",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "state-west-bengal-odisha",
      "access": "browser_login",
      "languages": [
        "bn",
        "hi",
        "en"
      ],
      "users": [
        "low-income",
        "rural"
      ],
      "evidence": "https://wb.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# Banglar Bari housing status

## When to use

- "Banglar Bari list e naam ache?"
- "Banglar Bari ki kisht aayi?"
- "Check my name in the Banglar Bari list"

## What you need

The user's district, block, gram panchayat and name or application details. The earlier https://banglaawas.gov.in link does not resolve (unverified), so the current page must be found first.

## Steps

1. Open https://wb.gov.in and look for the Panchayats and Rural Development department link and its Banglar Bari list or status page. If the site does not load or times out, do not retry in a loop; tell the user the portal is down and to try later.
2. If you cannot find the current list page, say so and ask the user to check the department page or the gram panchayat office.
3. Select district, block and gram panchayat as the user gave them. Search by name or application detail.
4. Read the beneficiary status and instalment details shown. Quote only what the page shows.
5. If the name is missing, tell the user to ask the BDO or panchayat office and to bring identity proof. Do not promise a result.
6. If a captcha appears, ask the user to read it from the screen and type it in chat; never try to solve it yourself.
7. If the page layout has changed and a field or link is missing, stop, describe what you see, and point the user to the official page in Sources.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Show Aadhaar and bank numbers back only as the last four digits.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or what is missing), then the next action. Say that portal details can change and that the official page is the final word.

## Sources

https://wb.gov.in
