---
name: in-everify-help
description: Walk through e-verifying a filed ITR (Aadhaar OTP, net banking, EVC) and the time limit; also an ITR-V pending verification (e-verify ITR, ITR-V).
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": { "emoji": "✅", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "income-tax",
        "access": "browser_login",
        "languages": ["hi", "en", "ta", "te", "bn"],
        "users": ["elders", "low-literacy-users", "salaried", "students"],
        "evidence": "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-verify",
        "checked": "2026-12-19",
      },
  }
---

# E-verify my ITR

## When to use

- "ITR e-verify kaise karun?"
- "My return says pending verification, what now?"
- "ITR e-verify seyyavum eppadi?"

## What you need

The user at their own computer with the OpenClaw browser enabled, and the acknowledgement number or the year. The user types the OTP, EVC or bank login themselves.

## Steps

1. Explain the choices listed on the official e-verify help page: Aadhaar OTP, net banking, bank or demat EVC, and others it lists. Say the return must be verified within 30 days of filing; check the page for the current limit.
2. Open https://www.incometax.gov.in/ in the OpenClaw browser and ask the user to log in.
3. Open the pending e-verification list and select the return for the year.
4. Help the user pick the method they can finish now: for Aadhaar OTP the OTP goes to the mobile linked to Aadhaar; for net banking the user logs in on the bank's page.
5. After verification, read back the success message and transaction ID. If the 30-day limit has passed, tell the user to read the portal's page on the late verification option and see a professional if needed.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves, or send it in chat for this one use.
7. If the portal is down, shows a maintenance notice, or the page looks different from these steps, tell the user, do not retry in a loop, and point to the linked official help page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back. Do not keep the user's documents, income figures or login details after the task.

## Reply

Reply in the user's language, very simple words. First line: verified or not yet. Then what to do next, one step at a time.

## Sources

https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-verify
https://www.incometax.gov.in/
