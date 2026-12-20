---
name: in-rbi-ombudsman-complaint
description: File or prepare a complaint to the RBI Ombudsman on CMS when a bank or fintech ignores a fraud or refund issue (RBI CMS, bank complaint, ombudsman)
homepage: https://cms.rbi.org.in
metadata:
  {
    "openclaw": { "emoji": "🏦", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "scams-safety",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["everyone"],
        "evidence": "https://cms.rbi.org.in",
        "checked": "2026-12-19",
      },
  }
---

# File an RBI Ombudsman complaint

## When to use

- "Bank sun nahi raha, RBI mein shikayat karni hai"
- "File RBI Ombudsman complaint"
- "Bank refund nahi de raha, kya karun"

## What you need

The user's logged-in session on their own machine (mobile OTP), the bank or entity name, what went wrong, amount, dates, and the bank's earlier complaint reference.
The user should have first complained to the bank; check the CMS page for the current rules on waiting time.

## Steps

1. Ask whether the user already complained to the bank and has a reference number and date. If not, tell them the bank must be approached first and the CMS site explains the conditions; read the page to confirm.
2. Open https://cms.rbi.org.in in the OpenClaw browser. If the page is down or changed, tell the user and link the site.
3. Choose to file a complaint. Login is by mobile OTP: ask the user to type it themselves, or send it in chat for this one use. If a captcha appears, ask the user to solve it.
4. Fill only what the user gave: complainant details, the regulated entity (bank or fintech), complaint category, amount, date, bank reference and a short factual description. Do not guess any dropdown; ask the user.
5. Attach documents the user provides (statement, SMS, earlier complaint reply). Show the full filled form to the user.
6. After the user's yes, submit. Read the complaint number shown and give it to the user.
7. If the user cannot or does not want the browser route, explain the steps and let them file on the site.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the OTP, login details or full account numbers. Keep only the complaint number if the user agrees.
Never store full Aadhaar, PAN, bank account or card numbers, OTPs or PINs in memory or files; show only the last four digits back.

## Reply

First line: filed or not, with the complaint number. Then what to expect and what to check on the portal.
Reply in the user's language (Hindi, Hinglish or English), short, with the key fact first, then the next action.

## Sources

https://cms.rbi.org.in
