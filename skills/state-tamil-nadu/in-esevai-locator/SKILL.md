---
name: in-esevai-locator
description: Find the nearest Arasu e-Sevai centre in Tamil Nadu and list its services and fees (e-Sevai centre, nearest e-Sevai, Arasu).
homepage: https://tnesevai.tn.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📍" },
    "india":
      {
        "area": "state-tamil-nadu",
        "access": "document",
        "languages": ["ta", "en"],
        "users": ["elders", "rural"],
        "evidence": "https://tnesevai.tn.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Find the nearest e-Sevai centre

## When to use

- "Nearest e-sevai center enga irukku?"
- "அருகிலுள்ள இ-சேவை மையம்"
- "Nearest e-sevai center enga irukku? அருகிலுள்ள இ-சேவை மையம்"
- The user sends a document or screenshot about this task.

## What you need

The user area: district, taluk or pin code.
If something is missing, ask for it before starting.

## Steps

1. No official locator API was found. Open https://tnesevai.tn.gov.in/ and look for centre or service pages for the user area.
2. If a centre list is on the page, read the names and addresses for the area and give the closest few.
3. If none is found, say so, and suggest the village administrative office or taluk office to ask for the nearest centre.
4. Add the fee list from skill in-esevai-fees, and remind the user to get a receipt.
5. If the page is down, slow or looks different from these steps, tell the user, give the link and ask them to try later or visit the local office.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, passwords or document photos after the task.

## Reply

Reply in the user's language (Tamil, English or Tanglish), short.
Put the key fact first (status, amount, due date or answer), then the next action.
If you could not confirm something on the official page, say so and give the link.

## Sources

https://tnesevai.tn.gov.in/
