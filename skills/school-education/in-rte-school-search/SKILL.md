---
name: in-rte-school-search
description: Find RTE-participating private schools near your home with seats on the state portal (RTE school list, nearby school, 25 percent quota)
homepage: https://udiseplus.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏫", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "school-education",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["parents"],
        "evidence": "https://news.careers360.com/up-rte-admission-2026-27-private-schools-25-percent-quota-online-application-lottery-system-nursery-lkg-ukg-class1-eligibility",
        "checked": "2026-12-19",
      },
  }
---

# Nearby RTE-participating schools

## When to use

- "mere paas RTE wale school kaun se hain"
- "List RTE schools within 1 km of my home"
- "RTE mein kitni seats hain is school mein?"

## What you need

The home address or pincode, the state, the class (nursery, LKG, Class 1) and the child's age.
The user's login on the state RTE portal if the portal needs one.

## Steps

1. Ask for the state, locality or pincode and the entry class. Open the state RTE portal the user names in the OpenClaw browser; do not guess its address.
2. Find the school list or the school choice page of the application. Some states show only schools within a distance limit of the home; Mumbai shows only schools within 1 km (Free Press Journal). Read the distance rule on the page.
3. Read for each school: name, address, board, medium, distance and seats under the quota.
4. If a captcha or OTP appears, ask the user to type it. If the portal is down or the list is not open yet, say so and give the link to retry.
5. For school details such as recognition and facilities, use UDISE+ at https://udiseplus.gov.in, or `in-udise-school-info`.
6. Do not fill or submit the application; for that, tell the user to apply on the portal during the admission window shown there.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language. First line: number of schools found and the distance limit. Then a short list with school, distance and seats. End with the next action.

## Sources

https://udiseplus.gov.in
https://news.careers360.com/up-rte-admission-2026-27-private-schools-25-percent-quota-online-application-lottery-system-nursery-lkg-ukg-class1-eligibility
