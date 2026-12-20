---
name: in-toll-fastag
description: Estimate highway tolls and get FASTag help on recharge, KYC and wrong deductions (toll plaza, FASTag balance, NHAI, Rajmargyatra, wrong deduction).
homepage: https://nhai.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚗", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["drivers", "families"],
        "evidence": "https://www.nhai.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Toll cost and FASTag help

## When to use

- "Delhi to Jaipur toll kitna"
- "FASTag balance kaise dekhe"
- "FASTag se galat paisa kat gaya, complaint kaise kare"

## What you need

For toll cost: the route, the vehicle type and one-way or return.
For FASTag: the vehicle number (last four digits are enough) and the issuing bank.

## Steps

1. For a toll estimate, open https://rajmargyatra.nhai.gov.in and enter the from and to places and the vehicle type. Read the toll plazas and the total shown.
2. For FASTag information, open https://fastag.ihmcl.com and https://nhai.gov.in for recharge, KYC and complaint pages. Balance and recharge happen in the issuing bank's or the user's own app.
3. For a wrong deduction, explain: note the toll plaza, date, time and amount, then raise it with the FASTag issuer through its app or helpline, and with NHAI through its official page. Do not give a helpline number unless the official page shows it.
4. No API is used. If the user must log in to a bank app, the user does it themselves.
5. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves.
6. If the page is down, has changed or does not match these steps, say so, give the link and ask the user to check it.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the vehicle number beyond the last four characters.
Never store full Aadhaar, PAN, bank account or card numbers.

## Reply

Give the toll total and the plazas first, marked as an estimate.
For complaints, give the numbered steps and the page to use.

## Sources

https://www.nhai.gov.in/
https://nhai.gov.in
https://rajmargyatra.nhai.gov.in
https://fastag.ihmcl.com
