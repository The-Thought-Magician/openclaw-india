---
name: in-abha-fetch-report
description: Open the ABHA PHR with the user's consent and list linked lab reports and prescriptions (ABHA, PHR, health records, ABDM, lab report).
homepage: https://phr.abdm.gov.in
metadata:
  {
    "openclaw": { "emoji": "🗂️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["everyone", "elders", "families"],
        "evidence": "https://newindiasamachar.pib.gov.in/WriteReadData/flipbook/2025/Aug/1st/English/files/basic-html/page31.html",
        "checked": "2026-12-19",
      },
  }
---

# Fetch reports from ABHA

## When to use

- "Mere ABHA ke saare reports dikhao"
- "Show my lab reports linked to ABHA"
- "ABHA mein papa ki prescription kahan dikhegi?"

## What you need

The user's ABHA number or ABHA address, and the mobile number linked to it. The user must be ready to type the OTP themselves. Ask which report or date range they want.

## Steps

1. Open https://phr.abdm.gov.in in the OpenClaw browser and choose login with ABHA number or ABHA address.
2. Ask the user to enter the ABHA number or address and to type the OTP sent to the linked mobile. Never read or guess the OTP yourself.
3. If a captcha appears, stop and ask the user to solve it in the browser window.
4. After login, open the section for health records or linked records. Read the list: record type, facility name, date.
5. Open only the records the user asked for. Summarise each in one line (type, date, facility). If the user wants a report explained, use `in-explain-lab-report-2`.
6. If the list is empty, say that no records are linked yet and that the lab or hospital must link them to the ABHA. Do not claim the user has no reports.
7. If the page is down or does not load, say so, ask the user to try again later and do not guess. If the page layout has changed and a field named here is missing, tell the user and point to the linked official page instead of guessing.
8. Log out of the portal when done.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not save report contents, the full ABHA number or the OTP. Show only the last four digits of the ABHA number.

## Reply

Reply in the user's language. First line: how many records were found and the newest date. Then one line per record. End with the next action, for example "Want one explained?".

## Sources

https://phr.abdm.gov.in
https://newindiasamachar.pib.gov.in/WriteReadData/flipbook/2025/Aug/1st/English/files/basic-html/page31.html
