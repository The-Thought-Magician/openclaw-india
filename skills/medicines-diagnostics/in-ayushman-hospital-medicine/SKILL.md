---
name: in-ayushman-hospital-medicine
description: Check Ayushman Bharat PM-JAY eligibility and find empanelled hospitals through the official site (Ayushman card, PMJAY, golden card, Ayushman dawai).
homepage: https://pmjay.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏥", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["elders", "families", "low-income"],
        "evidence": "https://pmjay.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# Ayushman card and medicine costs

## When to use

- "Ayushman card se dawai milegi?"
- "Is my family covered under PM-JAY? Find a hospital near me"
- "Ayushman card hospital list Patna"

## What you need

The state and district, and the mobile number or ration card details the portal asks for. The user must be ready to type the OTP and captcha. Ask which test, medicine or treatment they want to check.

## Steps

1. Open https://pmjay.gov.in in the OpenClaw browser. The site did not respond in the last check; If the page is down or does not load, say so, ask the user to try again later and do not guess.
2. For eligibility, use the beneficiary check on the site: choose the state, enter the mobile number, and ask the user to type the OTP and captcha.
3. For a hospital, use the hospital finder on the site: choose state, district, and specialty if asked. Read hospital name, address and type (public or private).
4. Explain that PM-JAY covers treatment packages in empanelled hospitals, not every medicine bought at a shop. Say whether the portal shows the package; if it does not, tell the user to ask the hospital's Ayushman Mitra desk.
5. Do not state cover limits, rates or the list of packages from memory; say to check the official site.
6. If the page layout has changed and a field named here is missing, tell the user and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep Aadhaar, ration card or family ID numbers. Show only the last four digits back.

## Reply

Reply in the user's language. First line: eligible or not as shown by the portal, or "portal not reachable". Then hospitals, one per line. End with the next action.

## Sources

https://pmjay.gov.in
