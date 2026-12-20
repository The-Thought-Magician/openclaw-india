---
name: in-create-abha
description: Guide the user to create an ABHA number or download the ABHA card on the official portal (ABHA card, health ID, ABDM, ABHA number).
homepage: https://abha.abdm.gov.in/abha/v3/register
metadata:
  {
    "openclaw": { "emoji": "🆔", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["everyone", "rural", "families"],
        "evidence": "https://newindiasamachar.pib.gov.in/WriteReadData/flipbook/2025/Aug/1st/English/files/basic-html/page31.html",
        "checked": "2026-12-19",
      },
  }
---

# Create or download my ABHA number

## When to use

- "ABHA card kaise banaye?"
- "Download my ABHA card"
- "Aadhaar se ABHA number banana hai"

## What you need

Whether the user wants to create or download, the mobile number linked to Aadhaar or the one to use, and the ABHA number if downloading. The user must type every OTP themselves.

## Steps

1. Open https://abha.abdm.gov.in/abha/v3/register in the OpenClaw browser.
2. To create: ask the user to choose Aadhaar or mobile as the route, to enter the number themselves, and to type the OTP. Never ask the user to read the Aadhaar number out in chat.
3. If a captcha appears, stop and ask the user to solve it in the browser window.
4. Fill the next screens (name, address, ABHA address) only from values the user gives. The portal suggests an ABHA address; let the user pick.
5. To download the card: use the portal's login option for an existing ABHA, ask the user to type the OTP, and then use the download option for the card. Save it only where the user says.
6. Before the final submit on any screen, read back the details and wait for approval.
7. If the OTP does not arrive, tell the user to check the mobile linked to Aadhaar and retry later. Do not retry in a loop.
8. If the page is down or does not load, say so, ask the user to try again later and do not guess. If the page layout has changed and a field named here is missing, tell the user and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store the full Aadhaar, ABHA number or OTP. Show only the last four digits.

## Reply

Reply in the user's language. First line: where the process stands (created, downloaded, waiting for OTP). Then the next action.

## Sources

https://abha.abdm.gov.in/abha/v3/register
https://newindiasamachar.pib.gov.in/WriteReadData/flipbook/2025/Aug/1st/English/files/basic-html/page31.html
