---
name: in-bocw-labour-card
description: Explain how to register as a construction worker with the state BOCW board and what benefits to ask for (majdoor card, BOCW, labour card).
homepage: https://mahabocw.in/
metadata:
  {
    "openclaw": {
      "emoji": "👷",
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
        "hi"
      ],
      "users": [
        "construction workers"
      ],
      "evidence": "https://eshram.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Construction worker (BOCW) registration

## When to use

- "Majdoor card kaise banta hai"
- "How do I register as a construction worker for benefits?"

## What you need

The user's state and the work done. Ask for the user's own login if they want the agent to open the state site.

## Steps

1. Ask for the state. BOCW registration is run by each state's labour welfare board; there is no common portal.
2. Find the board's official site. For Maharashtra the batch source is https://mahabocw.in/; for other states search for the state's BOCW board site and confirm it ends in .gov.in or .nic.in before use.
3. Open the registration page and read the eligibility and the document list shown there (usually proof of work days, age and ID; check the page).
4. If the user wants to register, fill only what they confirmed, show it, and wait for a yes before submitting. Ask the user to type any OTP or captcha. If a captcha or OTP appears, pause and ask the user to type it in the browser or send it in chat for this one use.
5. Also suggest e-Shram at https://eshram.gov.in/ and offer the `in-e-shram-card` skill.
6. If the user's state site is not found or is down, say so and point to the local labour office or a CSC. If the site is down, slow or looks different from this description, stop, tell the user, and give the link to retry later; do not guess fields.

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

https://eshram.gov.in/
https://mahabocw.in/
