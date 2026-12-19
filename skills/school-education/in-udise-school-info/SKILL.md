---
name: in-udise-school-info
description: Look up a school's UDISE code, recognition status, facilities and teachers on the UDISE+ report card (school recognition, UDISE, school info)
homepage: https://src.udiseplus.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🔎", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "school-education",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["parents"],
        "evidence": "https://newswav.com/article/punjab-panel-to-review-rejected-rte-admission-cases-A2605_QAuK6D",
        "checked": "2026-12-19",
      },
  }
---

# School information lookup

## When to use

- "is school ki recognition hai kya"
- "Find the UDISE code and facilities of this school"
- "School mein kitne teacher hain dekho"

## What you need

The school name, district and state, or the UDISE code if the user has it.
No login is needed; only public report cards are used.

## Steps

1. Ask for the school name, district, state, and the UDISE code if known.
2. Open https://src.udiseplus.gov.in/ in the OpenClaw browser and search by school name or code. There is no documented API; read the report card page.
3. If a captcha shows, ask the user to type it. If several schools match, show the list with address and ask which one.
4. Read: UDISE code, management type, recognition or approval status, classes, enrolment, teachers, and facilities such as toilets, drinking water, library, electricity.
5. Say the report card shows data as reported by the school for a given year; give that year. For recognition, tell the user to also ask the school for its recognition certificate and verify with the District Education Officer.
6. If the site is down or the school is not found, say so and suggest checking the spelling or the state's education department.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language. First line: school name, UDISE code and recognition status. Then key facilities and teachers, with the data year. End with the next action.

## Sources

https://src.udiseplus.gov.in/
https://newswav.com/article/punjab-panel-to-review-rejected-rte-admission-cases-A2605_QAuK6D
