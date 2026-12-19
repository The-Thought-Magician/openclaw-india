---
name: in-wb-krishak-bandhu
description: Check Krishak Bandhu farmer payment status and explain eligibility and the death benefit in West Bengal (Krishak Bandhu, kisan, taka).
homepage: https://krishakbandhu.net
metadata:
  {
    "openclaw": {
      "emoji": "🌱",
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
        "farmers"
      ],
      "evidence": "https://krishakbandhu.net",
      "checked": "2026-12-19"
    }
  }
---

# Krishak Bandhu payment and death benefit

## When to use

- "Krishak Bandhu taka kobe ashbe?"
- "Krishak Bandhu ka paisa aaya ya nahi?"
- "How does the Krishak Bandhu death benefit work?"

## What you need

The farmer's district, block and name or beneficiary details the page asks for. There is no API.

## Steps

1. Open https://krishakbandhu.net and find the beneficiary search or status page. If the site does not load or times out, do not retry in a loop; tell the user the portal is down and to try later.
2. Select district and block and search with the details the user gave.
3. Read the status, instalment and bank-linked remark shown.
4. For eligibility or the death benefit, read the page's scheme text and explain it in plain words. Do not state amounts the page does not show.
5. If the farmer is not listed, tell them to ask the block agriculture office, with land record proof, and not to pay anyone for enrolment.
6. If a captcha appears, ask the user to read it from the screen and type it in chat; never try to solve it yourself.
7. If the page layout has changed and a field or link is missing, stop, describe what you see, and point the user to the official page in Sources.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Show Aadhaar and bank numbers back only as the last four digits.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or what is missing), then the next action. Say that portal details can change and that the official page is the final word.

## Sources

https://krishakbandhu.net
