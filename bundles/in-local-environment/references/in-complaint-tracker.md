---
name: in-complaint-tracker
description: Track a CPGRAMS grievance or city complaint ID and draft an escalation or reminder (CPGRAMS, PG portal, shikayat status, registration number)
homepage: https://pgportal.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📝", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "local-environment",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["residents", "citizens"],
        "evidence": "https://pgportal.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Civic complaint tracker

## When to use

- "meri shikayat ka status?"
- "Check status of my CPGRAMS grievance"
- "Complaint 2 mahine se pending hai, reminder likho"

## What you need

The grievance registration number, or the mobile or email used to file it. For a city complaint, the portal name and the complaint ID.
The user must be signed in on the portal in the OpenClaw browser.

## Steps

1. Open https://pgportal.gov.in/ in the browser. Ask the user to sign in; the portal uses a captcha and an OTP, which the user types.
2. Open the status or track-grievance page, enter the registration number and read: status, the department it was forwarded to, the date, and any reply.
3. If the grievance is closed with a reply, read the reply to the user. If they are not satisfied, point to the appeal or feedback option shown on that page.
4. If it is pending, draft a short reminder quoting the registration number, date filed and the department. Show it to the user.
5. Only after the user says yes, add it using the portal's own option for it.
6. For a city or state complaint, ask for the official portal link; do not guess the site.
7. If the portal is down or the layout has changed, give the draft and link the page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Keep only the registration number if the user wants you to track it.

## Reply

Answer in the user's language, short, key fact first.
First line: current status and department. Then the reply or the next action.

## Sources

https://pgportal.gov.in/
