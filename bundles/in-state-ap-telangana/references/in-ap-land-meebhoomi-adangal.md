---
name: in-ap-land-meebhoomi-adangal
description: Look up AP land records on Meebhoomi: 1-B, adangal, ROR and ownership for a survey number (Meebhoomi, adangal, 1-B, pahani, Webland, pattadar).
homepage: https://meebhoomi.ap.gov.in
metadata:
  {
    "openclaw": { "emoji": "🗺️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["farmers", "landowners"],
        "evidence": "https://www.thehansindia.com/andhra-pradesh/mana-mitra-whatsapp-platform-crosses-50-lakh-users-1045599",
        "checked": "2026-12-19",
      },
  }
---

# AP Meebhoomi 1-B and adangal lookup

## When to use

- "Meebhoomi lo 1-B chupinchu"
- "adangal copy kavali"
- "Mere khet ka 1-B Meebhoomi se nikalo"

## What you need

District, mandal, village and survey or khata number. Ask for any that is missing.

## Steps

1. Open https://meebhoomi.ap.gov.in in the OpenClaw browser. It also covers Webland ROR and the pattadar passbook; the query pages are public and there is no documented API.
2. Choose the record type the user wants (1-B or adangal), then select district, mandal and village and enter the survey number.
3. Read the owner names, extent, land type and any remark.
4. The site can be slow or time out. If so, say so, retry once, and if it still fails ask the user to try later.
5. An online view is for information. For a certified copy, tell the user to apply at the village secretariat or the Tahsildar office.
6. If a captcha or OTP appears, stop and ask the user to type it; never guess it. If the page is down, times out or looks different from this description, tell the user, share the link, and ask them to check the official page or try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's details after the task.

## Reply

Answer in the user's language. First line: survey number and owner name(s). Then extent and land type, then the next action. Do not give legal advice on ownership.

## Sources

https://meebhoomi.ap.gov.in
