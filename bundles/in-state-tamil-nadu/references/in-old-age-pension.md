---
name: in-old-age-pension
description: Check eligibility, apply and track Tamil Nadu social security pensions on the e-District portal (muthiyor uthavi thogai, widow pension, old age pension).
homepage: https://tnedistrict.tn.gov.in
metadata:
  {
    "openclaw": { "emoji": "👵", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-tamil-nadu",
        "access": "browser_login",
        "languages": ["ta", "en"],
        "users": ["elders", "widows"],
        "evidence": "https://tnedistrict.tn.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Old age and widow pension

## When to use

- "Muthiyor uthavi thogai"
- "முதியோர் ஓய்வூதியம் எப்படி விண்ணப்பிப்பது"
- "How do I apply for the widow pension in Tamil Nadu?"

## What you need

Which pension the user wants, age, address, ration card details, and scanned documents the service page lists.

## Steps

1. Open https://tnedistrict.tn.gov.in in the OpenClaw browser. If the page does not load, is down, or looks different from this description, tell the user, share the link, and ask them to check the official page later; do not guess its contents.
2. Ask the user to log in with their registered mobile number. If a captcha appears, ask the user to type it themselves. If an OTP is sent to the user's phone, ask the user to type it or send it in chat for this one use; never reuse it.
3. Find the service for the social security scheme the user wants (old age, widow or similar), found under the social security schemes section in the service list. Read the document list and fee note shown on that service page and give them to the user first; that page is the authority, not this skill.
4. Read the eligibility rules shown for that scheme and compare them with the user's facts. Say clearly which rules the user seems to meet or miss; do not promise approval.
5. Fill the application fields only from details the user gave or from the documents they sent. Leave a field empty and ask if you are not sure of the value.
6. Upload only the files the user chose, in the format and size the page asks for. If the page rejects a file, tell the user what it said.
7. Show a summary of every field and file. Submit only after the user says yes (see Approval).
8. After submit, read the acknowledgement or application number and give it to the user. To track later, use the status option on the same portal with that number and report the stage shown.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, captcha text or uploaded document contents after the task.

## Reply

Reply in Tamil or English as the user writes. First line: what the document list is, or the application number and stage. Then the next action.

## Sources

https://tnedistrict.tn.gov.in
