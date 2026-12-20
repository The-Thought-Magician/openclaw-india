---
name: in-delhi-scholarship
description: Match a Delhi student to SC, ST, OBC or minority scholarships on e-District and list documents to prepare (scholarship, post-matric, minority merit)
homepage: https://edistrict.delhigovt.nic.in
metadata:
  {
    "openclaw": { "requires": { "config": ["browser.enabled"] }, "emoji": "🎓" },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["students"],
        "evidence": "https://edistrict.delhigovt.nic.in/in/en/public/services.html",
        "checked": "2026-12-19",
      },
  }
---

# Delhi scholarship match

## When to use

- "Delhi scholarship OBC student"
- "Mujhe SC post-matric scholarship ke liye kya chahiye?"
- "Which Delhi scholarships can I apply for after 12th?"

## What you need

Class or course, category (SC, ST, OBC, minority), family income as on the certificate, and whether the student studied in Delhi. The user logs in to e-District themselves.

## Steps

1. Ask the questions above. Do not assume eligibility; the income limit and rules are on the official scheme page, so read them there.
2. Open https://edistrict.delhigovt.nic.in in the OpenClaw browser. Ask the user to log in themselves; they type the mobile number, password, OTP and captcha.
3. Go to the services list at https://edistrict.delhigovt.nic.in/in/en/public/services.html. The list names SC, ST and OBC pre- and post-matric scholarships and minority merit scholarships. Open the matching one and read the eligibility, documents and last date shown.
4. If the portal is down or times out, say so, do not retry in a loop, and suggest trying again later.
5. If the page layout or menu names differ from this skill, describe what you see, do not guess, and point the user to the official page in Sources.
6. Give the user a checklist of documents from the page and any deadline shown there. If no date is shown, say to check the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep marksheets, income or caste certificate numbers after the chat.

## Reply

Reply in the user's language, short.
First line: the key fact (status, amount, due date or answer), then the next action.
If something could not be confirmed, say so and link the official page.

## Sources

https://edistrict.delhigovt.nic.in
https://edistrict.delhigovt.nic.in/in/en/public/services.html
