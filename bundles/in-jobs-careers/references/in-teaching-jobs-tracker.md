---
name: in-teaching-jobs-tracker
description: Track CTET, state TET, KVS, NVS and other teaching recruitment notices and dates (CTET, TET, KVS, NVS, teacher vacancy).
homepage: https://ctet.nic.in/
metadata:
  {
    "openclaw": { "emoji": "👩‍🏫", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "jobs-careers",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["graduates", "women"],
        "evidence": "https://upsc.gov.in/examinations/active-examinations",
        "checked": "2026-12-19",
      },
  }
---

# Teaching job and TET/CTET tracker

## When to use

- "CTET ka form kab aayega?"
- "KVS teacher vacancy"
- "Is there a new Navodaya teaching post notice?"

## What you need

The exam or body (CTET, state TET, KVS, NVS), the level (primary, TGT, PGT) and the user's state.

## Steps

1. Open the official site in the browser: https://ctet.nic.in/ for CTET, https://kvsangathan.nic.in/ for KVS, or https://navodaya.gov.in/ for NVS. There is no API; pages are HTML and PDF.
2. Find the latest notice. Read the posts, qualification, apply window, exam date and the fee last date as printed.
3. For a state TET, DSSSB or a university post, ask for the official site and use only that page.
4. Tell the user which qualification papers the notice asks for. Do not predict dates not yet announced.
5. Offer a reminder before the last date. If a captcha or OTP appears, ask the user to type it themselves or send it in chat for this one use. If the page is down, shows an error or looks different from this description, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep roll numbers, phone numbers, Aadhaar, PAN or bank details after the answer. Show only the last four digits of any ID back.

## Reply

Answer in the user's language.
First line: the key fact (date, status or answer).
Then the next action and the official link to check.

## Sources

https://ctet.nic.in/
https://kvsangathan.nic.in/
https://navodaya.gov.in/
https://upsc.gov.in/examinations/active-examinations
