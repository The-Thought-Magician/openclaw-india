---
name: in-patta-chitta-view
description: Look up Tamil Nadu patta and chitta by district, taluk, village and survey number and explain it (patta chitta, land record, Tamil Nilam, survey number).
homepage: https://eservices.tn.gov.in/eservicesnew/land/chitta.html
metadata:
  {
    "openclaw": { "emoji": "📑", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-tamil-nadu",
        "access": "browser_login",
        "languages": ["ta", "en"],
        "users": ["buyers", "farmers", "landowners"],
        "evidence": "https://eservices.tn.gov.in/eservicesnew/aboutthisportal.html",
        "checked": "2026-12-19",
      },
  }
---

# View patta and chitta

## When to use

- "Patta chitta download panna"
- "பட்டா சிட்டா பார்க்க வேண்டும்"
- "Show patta for survey number 45/1B in my village"

## What you need

District, taluk, village, survey number and sub-division, and whether to search by patta number or survey number.

## Steps

1. Open https://eservices.tn.gov.in/eservicesnew/land/chitta.html in the OpenClaw browser. If the page does not load, is down, or looks different from this description, tell the user, share the link, and ask them to check the official page later; do not guess its contents. It is a captcha form with no API and has been unreachable at times.
2. Choose the area type, district, taluk and village. Choose to search by survey number or patta number and enter it with the sub-division. If a captcha appears, ask the user to type it themselves. If an OTP is sent to the user's phone, ask the user to type it or send it in chat for this one use; never reuse it.
3. Open the result. Read: patta number, owner names, survey number and sub-division, extent of land and land type. Give them as printed.
4. Explain: patta is the record that names the land owner for revenue; chitta is the village land register extract for that survey number.
5. Say this online view is for reading; for legal use, the user should check the process on the official page. Save a copy only if the user asks.
6. If no record is found, ask the user to check the sub-division and village name and try once more.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, captcha text or uploaded document contents after the task.

## Reply

Reply in Tamil or English as the user writes. First line: owner name and extent as printed for that survey number. Then the next action.

## Sources

https://eservices.tn.gov.in/eservicesnew/land/chitta.html
https://eservices.tn.gov.in/eservicesnew/aboutthisportal.html
