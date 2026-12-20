---
name: in-jh-jac-result
description: Fetch a Jharkhand JAC 10th or 12th board result and marksheet details by roll number (JAC result, matric result Jharkhand, intermediate).
homepage: https://jac.jharkhand.gov.in
metadata:
  {
    "openclaw": { "emoji": "📝", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["students"],
        "evidence": "https://www.publicservicesmap.in/states/jharkhand",
        "checked": "2026-12-19",
      },
  }
---

# Jharkhand board (JAC) result and marksheet

## When to use

- "JAC 10th result"
- "matric result Jharkhand"
- "Check my JAC 12th result"

## What you need

Class (10th or 12th, and stream for 12th), exam year, roll code and roll number.

## Steps

1. Open https://jac.jharkhand.gov.in in the browser and find the result link for the class and year. The result pages are public.
2. Enter the roll code and roll number in the fields the page shows. If a captcha appears, ask the user to type it.
3. Read name, subject marks, total and result status. Compare to what the user said and flag any mismatch.
4. If results are not out or the site is busy on result day, say so and suggest retrying later or checking the official notice. For correction or re-evaluation, point to the notice on the JAC site.
5. If the page asks for a captcha or OTP, stop and ask the user to type it in the browser themselves.
6. If the JAC site is down, times out or has changed so that the fields below no longer match, do not guess. Tell the user, give the linked official page, and suggest trying again later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short. First line: pass or fail and total marks. Then subject marks and the next step.

## Sources

https://jac.jharkhand.gov.in
https://www.publicservicesmap.in/states/jharkhand
