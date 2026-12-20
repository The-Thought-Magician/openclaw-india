---
name: in-jh-jharsewa-status
description: Track a JharSewa application status by application number and download the certificate (Jharkhand application status, JharSewa).
homepage: https://jharsewa.jharkhand.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🔎", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["rural", "students"],
        "evidence": "https://jharsewa.jharkhand.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Track JharSewa application status

## When to use

- "JharSewa me application ka status"
- "Check my JharSewa application status"

## What you need

The JharSewa application number from the acknowledgement or SMS. Ask for it if missing.

## Steps

1. Open https://jharsewa.jharkhand.gov.in/ in the OpenClaw browser and find the application status page or box.
2. Type the application number exactly as given.
3. The status page uses a captcha: ask the user to type it. Never try to solve it yourself.
4. Read the status, the current stage and any remark or rejection reason shown.
5. If the certificate is issued, offer `in-jh-jharsewa-download` to fetch the PDF.
6. If it is pending, say which stage it is at and tell the user to contact the office named on the page; do not promise a date.
7. If the portal is down, shows a maintenance notice or times out, say so, do not retry in a loop, and ask the user to try later. If the page layout differs from these steps, read what is on screen, tell the user what changed, and follow the on-screen labels.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, passwords or captcha text after the task.

## Reply

Reply in the user's language (Hindi or English), short, with the key fact first, then the next action.
State the stage in one line, then the next action.

## Sources

https://jharsewa.jharkhand.gov.in/
