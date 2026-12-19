---
name: in-land-record-check
description: Find the state land record you need for PM-Kisan, loans or schemes (7/12 utara, khatauni, bhulekh, land record, jamabandi).
homepage: https://upbhulekh.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🗺️",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "welfare-schemes",
      "access": "browser_login",
      "languages": [
        "hi",
        "mr",
        "gu"
      ],
      "users": [
        "farmers"
      ],
      "evidence": "https://pgportal.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Land record lookup (7/12, Khatauni)

## When to use

- "Mera 7/12 utara dikhao"
- "Khatauni nikalna hai"
- "Show my land record for a crop loan"

## What you need

State, district, tehsil, village, and the survey, khasra or khata number or owner name.

## Steps

1. Ask for the state, district, tehsil, village and survey or khata number.
2. Open the state's land record site: https://upbhulekh.gov.in/ for Uttar Pradesh, https://bhulekh.mahabhumi.gov.in/ for Maharashtra. For other states find the official site (.gov.in or .nic.in). The old bhulekh.gov.in did not resolve, so do not use it.
3. Select district, tehsil and village, then the search by survey number, khata or name as the page allows. Ask the user to type any captcha. If a captcha or OTP appears, pause and ask the user to type it in the browser or send it in chat for this one use.
4. Read the record: owner name, area, survey number. Note that a viewed copy may not be a legal certified copy; tell the user to check the site for how to get one.
5. If the name or area is wrong, tell the user to go to the tehsil or revenue office with the documents; do not advise on legal disputes.
6. If the site is down, give the link to retry. If the site is down, slow or looks different from this description, stop, tell the user, and give the link to retry later; do not guess fields.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, captcha text, login details or copies of documents after the task.

## Reply

Answer in the user's language, short.
First line: the key fact (status, eligibility, or what to do first).
Then the next action and the official link. Say plainly when the user must check the official page or visit an office.

## Sources

https://upbhulekh.gov.in/
https://bhulekh.mahabhumi.gov.in/
https://pgportal.gov.in/
