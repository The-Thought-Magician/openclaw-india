---
name: in-bihar-rtps-status
description: Track a Bihar RTPS application status by application number and explain what is pending and the deadline (RTPS status, application status Bihar).
homepage: https://serviceonline.bihar.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🔎", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["everyone", "rural", "students"],
        "evidence": "https://indianmasterminds.com/news/bihar-rtps-portal-applications-disposal-panchayat-232852/",
        "checked": "2026-12-19",
      },
  }
---

# Track RTPS application status

## When to use

- "mera RTPS application ka status"
- "income certificate kab tak milega"
- "Check status of my Bihar RTPS application"

## What you need

The RTPS application number and the service name. If missing, ask the user to check their SMS or acknowledgement slip.

## Steps

1. Open https://serviceonline.bihar.gov.in/ in the browser and find the application status page. There is no API.
2. Enter the application number. The page uses a captcha, so ask the user to type it.
3. Read the status, the current stage or officer level, and any date or deadline the page shows. Do not compute a legal deadline yourself; state only what the page or the service's notified time limit on the page says.
4. If the application is delayed past the shown due date or rejected, offer `in-bihar-rtps-appeal`; if there is a rejection remark, offer `in-bihar-rtps-reject-reason`.
5. If the page asks for a captcha or OTP, stop and ask the user to type it in the browser themselves.
6. If RTPS Bihar is down, times out or has changed so that the fields below no longer match, do not guess. Tell the user, give the linked official page, and suggest trying again later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short. First line: status and stage. Then the due date if shown, and the next action.

## Sources

https://serviceonline.bihar.gov.in/
https://indianmasterminds.com/news/bihar-rtps-portal-applications-disposal-panchayat-232852/
