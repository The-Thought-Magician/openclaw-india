---
name: in-jh-jharsewa-income-cert
description: Guide a Jharkhand income certificate application on JharSewa (aay praman patra, income certificate, JharSewa).
homepage: https://jharsewa.jharkhand.gov.in/
metadata:
  {
    "openclaw": { "emoji": "💰", "requires": { "config": ["browser.enabled"] } },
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

# Apply for Jharkhand income certificate

## When to use

- "Jharkhand aay praman patra apply"
- "Help me apply for an income certificate on JharSewa"

## What you need

The user logged in on JharSewa (or willing to register) in the OpenClaw browser, and scans of the documents the portal asks for: identity proof, address proof, and the income proof the form lists
Ask for anything missing before starting. Required documents can change, so confirm the list on the portal page.

## Steps

1. Open https://jharsewa.jharkhand.gov.in/ in the OpenClaw browser and ask the user to log in or register themselves.
2. Find the service "Income Certificate" in the service list or search box. If you cannot find it, tell the user and show the closest names on screen.
3. Read the online form and fill only what the user gave you: applicant name, father or husband name, address, annual income, purpose. Ask for any other field instead of guessing.
4. Upload the documents the user supplied. If a file is too large or the wrong format, tell the user the portal limit shown on the page.
5. If a captcha or OTP appears, ask the user to type it themselves.
6. Before the final submit, show every field and file that will be sent, and wait for yes (see Approval).
7. After submit, read out the application ID shown on screen and tell the user to save the acknowledgement. Offer `in-jh-jharsewa-status` to track it.
8. Do not state fees, timelines or the issuing officer from memory; read them from the portal page or tell the user to check it.
9. If the portal is down, shows a maintenance notice or times out, say so, do not retry in a loop, and ask the user to try later. If the page layout differs from these steps, read what is on screen, tell the user what changed, and follow the on-screen labels.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep uploaded document scans after the task.
Do not keep OTPs, passwords or captcha text after the task.

## Reply

Reply in the user's language (Hindi or English), short, with the key fact first, then the next action.

## Sources

https://jharsewa.jharkhand.gov.in/
