---
name: in-rrb-cen-application-status
description: Guide a candidate to check RRB application status, exam city slip and e-call letter, and explain the result (RRB status, group D city slip).
homepage: https://www.rrbcdg.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🚆", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "jobs-careers",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["students"],
        "evidence": "https://www.freepressjournal.in/education/rrb-group-d-recruitment-2025-over-108-crore-applications-received-mumbai-zone-records-highest-numbers",
        "checked": "2026-12-19",
      },
  }
---

# RRB application status and exam city slip

## When to use

- "RRB group D exam city slip kaise dekhe"
- "Meri RRB application status check karo"
- "How do I download my RRB e-call letter?"

## What you need

The user's regional RRB, the notification (CEN) number and the user's own login: registration number and password or date of birth. Ask which RRB if unknown.

## Steps

1. Open https://www.rrbcdg.gov.in/ in the browser and pick the user's regional RRB from the links there.
2. On the regional site find the candidate login link for the notice the user applied to.
3. The user types their own login details and the captcha. If a captcha or OTP appears, ask the user to type it themselves or send it in chat for this one use.
4. After login read the application status, the exam city intimation, or the e-call letter link, as asked. Tell the user the status text exactly.
5. For a result, ask the user to open the result PDF and use the `in-result-and-cutoff-explainer` skill.
6. If the link is missing, the site is busy or the layout changed, say so and send the user to the linked page. If the page is down, shows an error or looks different from this description, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep roll numbers, phone numbers, Aadhaar, PAN or bank details after the answer. Show only the last four digits of any ID back.

## Reply

Answer in the user's language.
First line: the key fact (date, status or answer).
Then the next action and the official link to check.

## Sources

https://www.rrbcdg.gov.in/
https://www.freepressjournal.in/education/rrb-group-d-recruitment-2025-over-108-crore-applications-received-mumbai-zone-records-highest-numbers
