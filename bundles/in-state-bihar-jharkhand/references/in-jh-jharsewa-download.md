---
name: in-jh-jharsewa-download
description: Download an issued JharSewa certificate with the application ID and token (Jharkhand certificate download, aay praman patra, JharSewa).
homepage: https://jharsewa.jharkhand.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📥", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["parents", "rural", "students"],
        "evidence": "https://jharsewa.jharkhand.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Download JharSewa certificate by application ID

## When to use

- "JharSewa certificate download karna hai"
- "mera aay praman patra download karo application number se"
- "Download my JharSewa certificate, application ID is in the SMS"

## What you need

The application ID and the token (both are on the acknowledgement slip or the SMS from JharSewa), and the user logged in on the OpenClaw browser if the site asks for it.
If either is missing, ask for it; the application ID alone is not enough.

## Steps

1. Open https://jharsewa.jharkhand.gov.in/ in the OpenClaw browser.
2. Find the download-by-application-ID-and-token form on the home page (the certificate download box).
3. Type the application ID and the token exactly as given. Do not guess missing digits.
4. If a captcha appears, ask the user to type it. If an OTP is asked, ask the user to type it.
5. Show the user the ID you will submit and wait for yes (see Approval), then submit.
6. If a PDF opens or downloads, save it to the user's documents folder and tell the user the file name and location.
7. If the site says the certificate is not issued or the token is wrong, report the message as shown and suggest the status skill `in-jh-jharsewa-status`.
8. If the portal is down, shows a maintenance notice or times out, say so, do not retry in a loop, and ask the user to try later. If the page layout differs from these steps, read what is on screen, tell the user what changed, and follow the on-screen labels.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the application ID or token after the download; the certificate PDF stays only where the user asked.
Do not keep OTPs, passwords or captcha text after the task.

## Reply

Reply in the user's language (Hindi or English), short, with the key fact first, then the next action.

## Sources

https://jharsewa.jharkhand.gov.in/
