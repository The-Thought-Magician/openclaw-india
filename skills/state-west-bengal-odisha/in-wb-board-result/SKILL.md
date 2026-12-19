---
name: in-wb-board-result
description: Fetch WBBSE Madhyamik and WBCHSE HS results and explain correction and scrutiny steps (Madhyamik result, HS result, marksheet, WB board).
homepage: https://wbresults.nic.in
metadata:
  {
    "openclaw": {
      "emoji": "📄",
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
        "parents",
        "students"
      ],
      "evidence": "https://wbbse.wb.gov.in",
      "checked": "2026-12-19"
    }
  }
---

# WBBSE and WBCHSE result and marksheet

## When to use

- "Madhyamik result ki holo?"
- "WB HS result roll number se dekhna hai"
- "How to apply for scrutiny of my marks?"

## What you need

The exam (Madhyamik or HS), the year, and the roll number. The result pages need the roll number and a captcha.

## Steps

1. Open https://wbresults.nic.in and https://wbbse.wb.gov.in. Both did not respond on 2026-12-19 and are unverified, so be ready for them to be down or moved. If the site does not load or times out, do not retry in a loop; tell the user the portal is down and to try later.
2. Find the result link for the exam and year. Enter the roll number the user gave you. If a captcha appears, ask the user to read it from the screen and type it in chat; never try to solve it yourself.
3. Read the name, subject marks, total and pass or fail status. Quote them as shown.
4. For corrections or scrutiny, read the board's notice on the page for the process and dates, and quote only those. If none is shown, tell the user to check the board's site or the school.
5. On result day the sites are often slow; suggest waiting and trying again later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files. Do not keep the roll number or marks after the chat unless the user asks.

## Reply

Reply in the user's language, short, with the key fact first (status, amount, due date or what is missing), then the next action. Say that portal details can change and that the official page is the final word.

## Sources

https://wbresults.nic.in
https://wbbse.wb.gov.in
