---
name: in-lost-phone-upi
description: Secure UPI, SIM and wallets after a lost phone and block the IMEI on Sanchar Saathi CEIR (phone kho gaya, lost mobile, UPI block, CEIR, FIR)
homepage: https://ceir.sancharsaathi.gov.in/Home/index.jsp
metadata:
  {
    "openclaw": { "emoji": "📵", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "upi-payments",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["everyone"],
        "evidence": "https://ceir.sancharsaathi.gov.in/Home/index.jsp",
        "checked": "2026-12-19",
      },
  }
---

# Lost phone: secure my UPI

## When to use

- "phone kho gaya UPI band karo"
- "My phone was stolen, what do I do about my bank and UPI?"
- "Mera mobile chori ho gaya, IMEI block kaise karein?"

## What you need

Which bank accounts and UPI apps were on the phone, the SIM operator, and the phone's IMEI (on the box or invoice).
For the CEIR block the user needs the police complaint copy, an ID proof and the purchase invoice.
If the user has none of these, give the order below and ask for them one at a time.

## Steps

1. Tell the user to act fast, in this order: call the SIM operator to block the SIM, then call each bank to block UPI and cards. Ask the user to find each bank's number on the bank's own website or card, not from a search ad.
2. Tell the user to file a police complaint and keep the copy. CEIR needs it.
3. Open https://ceir.sancharsaathi.gov.in/Home/index.jsp in the OpenClaw browser. The old /Home/ceir path returned 404, so do not use it.
4. Choose the block-lost/stolen-mobile option and read the form: mobile number, IMEI, make and model, date and place of loss, police complaint number, ID proof, invoice. Fill only what the user gave.
5. Captcha and OTP go to the user's other number. The user types them.
6. Show the filled form. After the user says yes, let the user press submit. Note the request ID shown and tell the user to keep it.
7. If the page is down, changed or asks for something not listed, stop and send the user to the linked page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep full account, card, Aadhaar or PAN numbers, UPI IDs or phone numbers from what the user sends; show only the last four digits back.

## Reply

Reply in the user's language. First line: what to do right now (block SIM and UPI). Then CEIR status and the request ID if submitted.

## Sources

https://ceir.sancharsaathi.gov.in/Home/index.jsp
