---
name: in-state-police-defence-recruitment
description: Track state police, Agniveer and paramilitary (CAPF, SSC GD) rallies and notices (police bharti, Agniveer, army rally, constable).
homepage: https://joinindianarmy.nic.in/
metadata:
  {
    "openclaw": { "emoji": "🪖", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "jobs-careers",
        "access": "browser_login",
        "languages": ["hi", "pa", "mr", "en"],
        "users": ["rural-youth", "students"],
        "evidence": "https://www.freepressjournal.in/education/rrb-group-d-recruitment-2025-over-108-crore-applications-received-mumbai-zone-records-highest-numbers",
        "checked": "2026-12-19",
      },
  }
---

# Police, army and defence recruitment tracker

## When to use

- "Agniveer rally kab hai mere jile me?"
- "UP police constable bharti kab?"
- "Army ki bharti ka notice dikhao"

## What you need

The service (army, air force, navy, state police, CAPF), the user's state and district, and the post.

## Steps

1. Open the service's official site in the browser: https://joinindianarmy.nic.in/ (returned 503 when checked), https://indianairforce.nic.in/ or https://joinindiannavy.gov.in/. For state police, ask the user for their state police board site.
2. Read the latest notice or rally schedule: post, date, place, age and the apply window. There is no API.
3. For rallies, find the user's district in the schedule and say the date and venue as printed.
4. If a site does not load, say so. Do not use unofficial links as the source. The earlier agnipathvayu.cdac.in address did not resolve, so do not use it.
5. Tell the user to carry the documents the notice lists. If a captcha or OTP appears, ask the user to type it themselves or send it in chat for this one use. If the page is down, shows an error or looks different from this description, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep roll numbers, phone numbers, Aadhaar, PAN or bank details after the answer. Show only the last four digits of any ID back.

## Reply

Answer in the user's language.
First line: the key fact (date, status or answer).
Then the next action and the official link to check.

## Sources

https://joinindianarmy.nic.in/
https://indianairforce.nic.in/
https://joinindiannavy.gov.in/
https://www.freepressjournal.in/education/rrb-group-d-recruitment-2025-over-108-crore-applications-received-mumbai-zone-records-highest-numbers
