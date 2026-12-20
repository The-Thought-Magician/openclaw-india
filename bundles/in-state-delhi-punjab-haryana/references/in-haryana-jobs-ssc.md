---
name: in-haryana-jobs-ssc
description: Match a Haryana youth to jobs and skill schemes on the Haryana Kaushal Rozgar Nigam portal, with the user logged in (HKRN, rozgar, skill job)
homepage: https://hkrnl.in
metadata:
  {
    "openclaw": { "requires": { "config": ["browser.enabled"] }, "emoji": "💼" },
    "india":
      {
        "area": "state-delhi-punjab-haryana",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["youth"],
        "evidence": "https://hkrnl.in",
        "checked": "2026-12-19",
      },
  }
---

# Haryana Kaushal Rozgar job match

## When to use

- "job Haryana skill"
- "Haryana mein naukri kaise milegi?"
- "Find skill jobs for 12th pass in Haryana"

## What you need

Education, skills, district, and the kind of work wanted. The user logs in to HKRN themselves.

## Steps

1. Ask the questions above and write a short profile summary for the user to confirm.
2. Open https://hkrnl.in in the OpenClaw browser. Ask the user to log in themselves; they type the mobile number, password, OTP and captcha.
3. Go to the jobs or skill schemes list. Read the vacancies or schemes that match the profile: title, location, eligibility and how to apply. Do not state salaries or eligibility from memory.
4. If the portal is down or times out, say so, do not retry in a loop, and suggest trying again later.
5. If the page layout or menu names differ from this skill, describe what you see, do not guess, and point the user to the official page in Sources.
6. Give the user a short list of matches with the link, and let them apply themselves.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the CV, Aadhaar or mobile number after the chat.

## Reply

Reply in the user's language, short.
First line: the key fact (status, amount, due date or answer), then the next action.
If something could not be confirmed, say so and link the official page.

## Sources

https://hkrnl.in
