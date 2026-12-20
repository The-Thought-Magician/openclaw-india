---
name: in-od-bhulekh
description: Fetch an Odisha land record of rights, khatiyan and plot details on Bhulekh (Odisha Bhulekh, RoR, khatiyan, tahasil, plot).
homepage: https://bhulekh.ori.nic.in
metadata:
  {
    "openclaw": { "emoji": "🗺️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "browser_login",
        "languages": ["or", "hi", "en"],
        "users": ["farmers", "property buyers", "rural"],
        "evidence": "https://bhulekh.ori.nic.in",
        "checked": "2026-12-19",
      },
  }
---

# Odisha Bhulekh record of rights lookup

## When to use

- "mo jami ra RoR dekhantu"
- "Mera khatiyan aur plot ka record Odisha Bhulekh pe dikhao"
- "Show the record of rights for my plot in Odisha"

## What you need

District, tahasil, village and either the plot number, khatiyan number or owner name. Ask for whatever is missing.

## Steps

1. Open https://bhulekh.ori.nic.in in the OpenClaw browser. The other host, bhulekh.odisha.gov.in, did not resolve when checked, so use the first link.
2. Choose the search type (plot, khatiyan or owner name), then select district, tahasil and village from the lists.
3. Enter the plot or khatiyan number. If a captcha or OTP appears, ask the user to type it themselves. The search is public and has no API.
4. Read the result: owner names, khatiyan number, plot number, land kind, area and any remarks. Copy them as shown; do not correct spellings.
5. If no record is found, check the village and plot number with the user and retry once. If it still fails, say the record may not be digitised and point to the tahasil office.
6. If the page is down, times out or looks different from this description, tell the user, give the link and ask them to try later; do not guess values.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep names, ID numbers or application details after the answer unless the user asks for a reminder.

## Reply

Reply in the user's language (Odia, Hindi or English), short.
Start with the plot and khatiyan with owner and area. Then say what to do if the record looks wrong: apply for correction at the tahasil office.

## Sources

https://bhulekh.ori.nic.in
