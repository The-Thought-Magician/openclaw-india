---
name: in-court-complex-locator
description: Find the court, taluka court or police station that covers an address using eCourts court lists (court locator, jurisdiction, thana, which court)
homepage: https://services.ecourts.gov.in/ecourtindia_v6/
metadata:
  {
    "openclaw": { "emoji": "📍", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "legal-police",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["farmers", "litigants"],
        "evidence": "https://www.drishtiias.com/daily-updates/daily-news-analysis/digital-transformation-of-indian-judiciary/print_manually",
        "checked": "2026-12-19",
      },
  }
---

# Find court complex/ police station

## When to use

- "Mere area ka court kaun sa hai?"
- "Which court covers my village?"
- "Hamare gaon ka thana kaun sa lagta hai?"

## What you need

The address with village or town, taluka or tehsil, district and state. Ask whether the user needs the civil court, criminal court or police station.

## Steps

1. Open the eCourts services portal at https://services.ecourts.gov.in/ and use the court complex lists for the user's state and district.
2. Match the taluka or town to the court complex or establishment listed. Give the name and the district.
3. For a police station, tell the user to check the state police website's station list or ask at the nearest station. If the user needs a map, an OpenStreetMap lookup can show the place; do not claim it shows legal jurisdiction.
4. Say clearly that the list is a guide and jurisdiction can depend on the type of case or the offence. Tell the user to confirm with the court registry or a lawyer.
5. There is no open API; if the portal is down or has changed, give the link and ask the user to try later. If a captcha shows, ask the user to type it, or to send it in chat for this one use; never try to bypass it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Keep only what the user asks you to remember. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first, then the next action. Say plainly that this is an explanation of the official process, not legal advice, and point to a lawyer or the District Legal Services Authority for decisions.

## Sources

https://services.ecourts.gov.in/
