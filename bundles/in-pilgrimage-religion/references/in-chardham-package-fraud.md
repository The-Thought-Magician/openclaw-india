---
name: in-chardham-package-fraud
description: Check a Char Dham tour package quote for scam signs, operator registration and complaint route (fake package, tour operator, cyber fraud).
homepage: https://uttarakhandtourism.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚨" },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "document",
        "languages": ["hi"],
        "users": ["elders", "families"],
        "evidence": "https://www.theweek.in/news/india/2025/06/24/char-dham-yatra-breaks-records-with-unprecedented-number-of-pilgrims.amp.html",
        "checked": "2026-12-19",
      },
  }
---

# Char Dham package scam check

## When to use

- "Char Dham package 25000 me, sahi hai?"
- "Is this tour operator registered with Uttarakhand Tourism?"
- The user forwards a WhatsApp quote or brochure.

## What you need

The quote as text, a screenshot or PDF: operator name, phone, GST number, price, what is included, payment account. Ask how many days, people and the travel dates.

## Steps

1. Read the quote: operator name, GST number, itinerary, inclusions, price per person, payment method and refund terms.
2. Look for red flags: full payment demanded to a personal UPI or account, no GST or office address, price far below usual, promise of guaranteed darshan or registration, pressure to pay today.
3. Open https://uttarakhandtourism.gov.in with `web_fetch` and look for the registered tour operator information. If you cannot find a searchable list, say so and ask the user to check the site or call the office listed on it.
4. Tell the user that Char Dham registration is done on the official portal; see the `in-chardham-registration` skill, and do not pay an operator for a slot outside it.
5. If the user has paid and suspects fraud, point to https://cybercrime.gov.in to file a complaint and say to inform the bank at once. Do not quote a helpline number from memory.
6. Never say an operator is a fraud or is genuine for certain; say what the checks show.

## Privacy

Do not keep the operator's phone or account numbers after the check. Never store full Aadhaar, PAN, passport, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language.
First line: red flags found, or none found, and whether the operator was listed. Then the next action, for example "Do not pay yet; check the registration".

## Sources

https://uttarakhandtourism.gov.in
https://cybercrime.gov.in
