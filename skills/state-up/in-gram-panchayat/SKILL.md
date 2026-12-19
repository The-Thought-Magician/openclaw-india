---
name: in-gram-panchayat
description: Show a UP gram panchayat's works and funds from public eGramSwaraj reports (gaon ka vikas, panchayat budget, gram sabha, eGramSwaraj).
homepage: https://egramswaraj.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🏘️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["everyone", "rural", "urban"],
        "evidence": "https://panchayatiraj.up.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Gram panchayat budget / works lookup

## When to use

- "gaon ka vikas paisa"
- "Show me the works and funds of my gram panchayat"

## What you need

State, district, block and gram panchayat name (Uttar Pradesh unless the user says otherwise).
Optionally the financial year.

## Steps

1. Ask for district, block and gram panchayat if missing. Spell them as the portal lists them.
2. Open https://egramswaraj.gov.in/ in the OpenClaw browser. The public reports need no login for most views; if a page asks for login, stop and tell the user the report is not public.
3. Go to the public reports or planning and progress section, pick Uttar Pradesh, then district, block and panchayat, and the financial year.
4. Read the works planned, works done and the funds shown. Report numbers exactly as shown with their year; do not add or estimate.
5. For the state panchayati raj department, point to https://panchayatiraj.up.gov.in/ and say it was not checked for this skill.
6. If a captcha appears, show it to the user and ask them to type it or send the answer; never try to bypass it.
7. If the page is down, slow or looks different from these steps, say so, do not guess field names, and ask the user to try later or to follow the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Nothing personal is needed; do not keep names of individuals from the reports.

## Reply

Answer in the user's language, short, with the key fact first: total funds and number of works first, then the biggest items and where to see the full report.

## Sources

https://egramswaraj.gov.in/
https://panchayatiraj.up.gov.in/
