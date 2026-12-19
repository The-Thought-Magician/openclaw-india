---
name: in-wb-wbpsc-exam
description: Alert on WBPSC, WBSSC and WB Police recruitment notices, dates and admit cards from public notice pages (WBPSC, WBSSC, clerkship, police).
homepage: https://www.westbengalssc.com
metadata:
  {
    "openclaw": { "emoji": "📢", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["bn", "hi", "en"],
        "users": ["jobseekers", "students"],
        "evidence": "https://wbpsc.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# WBPSC and WBSSC exam alerts

## When to use

- "WBPSC clerkship notification"
- "WBSSC ka naya notification aaya kya?"
- "When is the WB Police recruitment admit card out?"

## What you need

Which body (WBPSC, WBSSC, WB Police), the post or exam, and the user's qualification.

## Steps

1. Open the notice page in the OpenClaw browser: https://wbpsc.gov.in, https://www.westbengalssc.com or https://wbpolice.gov.in/recruitment.
2. These sites have no API and wbpsc.gov.in may be slow or time out. If a page fails, try the others and say which failed.
3. Find notices that match the post. Read the title, date, last date to apply, and exam or admit card date.
4. Check the user's qualification against the notice and say if it looks met.
5. If a captcha or OTP appears, stop and ask the user to enter it. If the site is down, times out or looks different from these steps, say so, do not guess, and send the user to the linked official page to check.
6. Do not apply for the user. Link the notice and the official apply page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: the matching notice and the last date. Then the requirement and the link. Reply in the user's language.

## Sources

https://wbpsc.gov.in
https://www.westbengalssc.com
https://wbpolice.gov.in/recruitment
