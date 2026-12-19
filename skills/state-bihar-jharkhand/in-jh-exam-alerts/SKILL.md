---
name: in-jh-exam-alerts
description: Track JSSC, JPSC and Jharkhand police vacancy notices, admit cards and results from official pages (JSSC, JPSC, Jharkhand vacancy, admit card).
homepage: https://jssc.jharkhand.gov.in
metadata:
  {
    "openclaw": { "emoji": "📢", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["jobseekers"],
        "evidence": "https://jpsc.gov.in",
        "checked": "2026-12-19",
      },
  }
---

# JSSC/JPSC/Jharkhand police vacancy and exam alerts

## When to use

- "JSSC ka form kab aayega"
- "JPSC ka naya notification"
- "Is my JSSC admit card out?"

## What you need

Which exam or board (JSSC, JPSC, police) and the post name. The pages are public, so no login is needed.

## Steps

1. Fetch the notice pages with web_fetch: https://jssc.jharkhand.gov.in for JSSC and https://jpsc.gov.in for JPSC. The old jssc.nic.in address did not resolve, so do not use it.
2. Look for the latest notices, advertisements, admit card and result links. Match the post or exam the user named.
3. Report the title, date and the link of each match. Quote dates, fees and vacancy counts only as the notice states them.
4. If a page is down or has changed, say so and give the base link. Never pass on dates heard from social media or coaching sites.
5. If the page asks for a captcha or OTP, stop and ask the user to type it in the browser themselves.
6. If the board site is down, times out or has changed so that the fields below no longer match, do not guess. Tell the user, give the linked official page, and suggest trying again later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short. First line: the newest matching notice and its date. Then the link and the next date to watch.

## Sources

https://jssc.jharkhand.gov.in
https://jpsc.gov.in
