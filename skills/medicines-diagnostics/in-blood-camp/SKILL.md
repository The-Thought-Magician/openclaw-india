---
name: in-blood-camp
description: List upcoming blood donation camps from the e-RaktKosh camp page for the user's city (blood camp, rakt daan shivir, donation camp near me).
homepage: https://eraktkosh.mohfw.gov.in
metadata:
  {
    "openclaw": { "emoji": "🩸", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["students", "youth"],
        "evidence": "https://eparlib.nic.in/bitstream/123456789/2977859/1/AU816_RQB8VY.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Find blood donation camp

## When to use

- "Blood camp kab hai?"
- "Blood donation camps near me this month"
- "Mere shehar mein rakt daan shivir kab lagega?"

## What you need

The state, district or city, and the month if the user has one. Ask if missing.

## Steps

1. Open https://eraktkosh.mohfw.gov.in in the OpenClaw browser and find the blood donation camp listing. It is a public page and has no API.
2. Choose the state and district, and the date range if the page offers one.
3. If a captcha appears, stop and ask the user to solve it in the browser window.
4. Read each camp: organiser, venue, date and time. List the next few by date.
5. If no camp is listed, say so and note that the list may be incomplete. Suggest asking the nearest blood bank.
6. If the page is down or does not load, say so, ask the user to try again later and do not guess. If the page layout has changed and a field named here is missing, tell the user and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the user's location after the task.

## Reply

Reply in the user's language. First line: number of camps found and the nearest date. Then one camp per line.

## Sources

https://eraktkosh.mohfw.gov.in
https://eparlib.nic.in/bitstream/123456789/2977859/1/AU816_RQB8VY.pdf
