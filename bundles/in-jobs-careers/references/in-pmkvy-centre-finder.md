---
name: in-pmkvy-centre-finder
description: Find nearby PMKVY and Skill India training centres and courses by city (PMKVY, training centre, Skill India, NSDC).
homepage: https://www.nsdcindia.org/
metadata:
  {
    "openclaw": { "emoji": "📍", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "jobs-careers",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["rural-youth", "women"],
        "evidence": "https://www.skillindiadigital.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Find a PMKVY or Skill India training centre

## When to use

- "mere shehar me skill training center"
- "PMKVY centre near me for electrician course"
- "Find Skill India training in Patna"

## What you need

The user's city or district and state, and the course or trade they want. If missing, ask.

## Steps

1. Open https://www.skillindiadigital.gov.in/ in the browser and look for the training centre or course search. There is no API, so read the pages.
2. Enter the state, district and course in the search fields. Read each result's name, course, address and contact if the page shows them.
3. If the search needs a login, ask the user to log in and type any OTP or captcha themselves.
4. Also check the NSDC site https://www.nsdcindia.org/ for centre or partner lists.
5. Give the top results. Tell the user to call the centre first to confirm seats, fees and dates, because the page may be old. If the page is down, shows an error or looks different from this description, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep roll numbers, phone numbers, Aadhaar, PAN or bank details after the answer. Show only the last four digits of any ID back.

## Reply

Answer in the user's language.
First line: the key fact (date, status or answer).
Then the next action and the official link to check.

## Sources

https://www.skillindiadigital.gov.in/
https://www.nsdcindia.org/
