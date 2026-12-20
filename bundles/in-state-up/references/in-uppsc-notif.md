---
name: in-uppsc-notif
description: Summarise new UPPSC and UPSSSC recruitment notices, dates and eligibility (UP vacancy, UPPSC, UPSSSC, sarkari naukri, PET, notification)
homepage: https://uppsc.up.nic.in/
metadata:
  {
    "openclaw": { "emoji": "📢", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["job-seekers", "parents", "students"],
        "evidence": "https://upsssc.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Track UPPSC and UPSSSC vacancy notices

## When to use

- "UP mein naye vacancies"
- "UPSSSC ki naya vigyapan kya aaya hai?"
- "Any new UPPSC notice I can apply for?"

## What you need

The post, qualification or age the user cares about, if they have one.
No login is needed to read notices.

## Steps

1. Open https://uppsc.up.nic.in/ in the browser and find the advertisements or notices section.
2. Open https://upsssc.gov.in/ the same way. If it does not load, say so and use only the UPPSC page.
3. List each new notice with: post name, advertisement or notice number, opening and closing dates for the form, and the eligibility lines (qualification, age limit) as written on the page.
4. If the user gave a qualification or age, mark which notices appear to match, and say to read the full PDF notice to confirm.
5. If a page shows a captcha, asks for a login, is down, or has changed layout, tell the user, and give the link so they can open it themselves. Do not guess dates from memory.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's registration number, date of birth or phone number.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Hindi or Hinglish as the user writes. First line: how many new notices and the nearest last date. Then one line per notice. End with the official link and 'check the PDF notice before applying'.

## Sources

https://uppsc.up.nic.in/
https://upsssc.gov.in/
