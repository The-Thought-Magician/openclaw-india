---
name: in-bihar-prepaid-meter
description: Explain Bihar smart prepaid meter balance, recharge and wrong-deduction complaints (smart meter, prepaid meter recharge, SBPDCL, NBPDCL).
homepage: https://sbpdcl.co.in
metadata:
  {
    "openclaw": { "emoji": "🔌", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["households", "shopkeepers"],
        "evidence": "https://betastate.bihar.gov.in/righttoact.aspx",
        "checked": "2026-12-19",
      },
  }
---

# Bihar smart prepaid meter recharge and complaints

## When to use

- "smart meter me paisa jaldi kat raha hai"
- "prepaid meter recharge kaise kare"
- "Why is my prepaid meter balance dropping fast?"

## What you need

The consumer number or meter number, the company (SBPDCL or NBPDCL) and, for a complaint, recent recharge amounts and balance readings. The user may send a screenshot of the company app or the SMS.

## Steps

1. Read any screenshot or SMS the user sends: balance, last recharge, date, units, daily deduction.
2. Explain in plain words that the balance falls with units used plus fixed charges as shown in the app or bill. Do not state tariff rates; send the user to the company site for current rates.
3. To recharge, tell the user to use the SBPDCL or NBPDCL site or app (https://sbpdcl.co.in, https://nbpdcl.co.in). There is no public API, so open the site in the browser only if the user asks and logs in themselves.
4. For a wrong-deduction complaint, draft a note: consumer number, dates, balance before and after, amount that looks wrong. Offer helpline 1912 or the complaint link on the company site.
5. Stop before the final recharge or complaint button for approval.
6. If the page asks for a captcha or OTP, stop and ask the user to type it in the browser themselves.
7. If the company site or app is down, times out or has changed so that the fields below no longer match, do not guess. Tell the user, give the linked official page, and suggest trying again later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short. First line: current balance and last recharge if known. Then the likely reason for the drop and the next action (recharge or complaint).

## Sources

https://sbpdcl.co.in
https://nbpdcl.co.in
https://betastate.bihar.gov.in/righttoact.aspx
