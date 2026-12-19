---
name: in-jh-jharbhoomi
description: View Jharkhand land records on Jharbhoomi: khatiyan, jamabandi and plot details (jharbhoomi, khatiyan, jamabandi, zameen record).
homepage: https://jharbhoomi.jharkhand.gov.in
metadata:
  {
    "openclaw": { "emoji": "🗺️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["farmers", "landowners"],
        "evidence": "https://jharbhoomi.jharkhand.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Jharkhand land records (jharbhoomi) lookup

## When to use

- "khatiyan dekhna hai"
- "apni zameen ka record Jharkhand"
- "Check jamabandi for my plot in Ranchi"

## What you need

District, anchal (block), halka or mauza, and the plot number, khata number or owner name. The page has a captcha and no API.

## Steps

1. Open https://jharbhoomi.jharkhand.gov.in in the browser and find the option to view the record (khatiyan, jamabandi or plot).
2. Select district, anchal, halka and mauza from the dropdowns, then search by plot, khata or name as the user knows.
3. Ask the user to type the captcha. Read the owner, area, plot and any remarks shown.
4. If no record is found, try a spelling variant or another search type and say so. If the page is down or changed, give the link and ask to retry later.
5. A viewed record is for information. For a certified copy, point to the anchal office process on the page.
6. If the page asks for a captcha or OTP, stop and ask the user to type it in the browser themselves.
7. If Jharbhoomi is down, times out or has changed so that the fields below no longer match, do not guess. Tell the user, give the linked official page, and suggest trying again later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Do not keep the user's land record details after answering unless asked.

## Reply

Answer in the user's language, short. First line: owner, plot and area found. Then any mismatch seen and the next action.

## Sources

https://jharbhoomi.jharkhand.gov.in/
