---
name: in-cghs-rates
description: Look up the CGHS package rate for a test or procedure on the CGHS rate list (CGHS rate list, MRI rate, CGHS package, pensioner, empanelled lab).
homepage: https://cghs.mohfw.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏥", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["government employees", "pensioners", "families"],
        "evidence": "https://cghs.mohfw.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# CGHS rate for a test or procedure

## When to use

- "CGHS mein MRI ka rate kya hai?"
- "CGHS rate for HbA1c test in Delhi"
- "CGHS rate list dikhao CT scan ke liye"

## What you need

The test or procedure name, the city (CGHS rates depend on the city tier), and the ward type if it is a procedure.

## Steps

1. Open https://cghs.mohfw.gov.in in the OpenClaw browser and go to the Rate List search. It is public and needs no login.
2. Select the city tier or city, the facility type and the ward type if the page asks for them.
3. Search the test or procedure by name. Read the name, code and rate for each match.
4. If there are several close matches (for example MRI with and without contrast), list them and let the user choose.
5. If a hospital bills above the rate, say the user can ask the CGHS wellness centre or the hospital desk; do not give a helpline number from memory.
6. If a captcha appears, stop and ask the user to solve it in the browser window. If the page is down or does not load, say so, ask the user to try again later and do not guess. If the page layout has changed and a field named here is missing, tell the user and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep CGHS card numbers or beneficiary IDs.

## Reply

Reply in the user's language. First line: test name, city tier and the rate shown. Then variants and the next action.

## Sources

https://cghs.mohfw.gov.in
