---
name: in-new-pan-apply
description: Guide a new instant e-PAN application with Aadhaar OTP on the income tax portal (new PAN card, instant e-PAN, Aadhaar PAN)
homepage: https://www.incometax.gov.in/iec/foportal/
metadata:
  {
    "openclaw": {
      "emoji": "🪪",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "income-tax",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "gig-workers",
        "students"
      ],
      "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
      "checked": "2026-12-19"
    }
  }
---

# Apply for instant e-PAN

## When to use

- "Naya PAN card banana hai"
- "Instant e-PAN kaise milega?"
- "I need a PAN urgently, Aadhaar OTP"

## What you need

The user's logged-in or open browser, the user's Aadhaar number typed by the user, and a mobile number linked to Aadhaar to get OTP. Ask whether the user already has a PAN; if yes, stop and say so.

## Steps

1. Open https://www.incometax.gov.in/iec/foportal/ and find Instant e-PAN under Quick Links.
2. Choose Get New e-PAN, and ask the user to type their Aadhaar number in the page; do not keep it.
3. Tick the consent boxes only after the user agrees, then ask the user to enter the OTP sent to the Aadhaar-linked mobile.
4. Check the details prefilled from Aadhaar with the user, add email if asked, and continue.
5. Show the user the details before the final submit, then submit after approval.
6. Note the acknowledgement number and tell the user the e-PAN usually arrives as a PDF on the email or on the portal's check status page; do not promise a time.
7. If it says an e-PAN cannot be issued (already has PAN, or Aadhaar mobile not linked), give the reason and the other routes in the in-pan-correction-2 skill.
8. If a captcha or OTP appears, stop and ask the user to enter it. If the portal is down, shows an error, or a page looks different from these steps, tell the user, share the link, and ask them to retry later; do not guess.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store the user's portal password, OTP, full PAN, Aadhaar or bank account numbers in memory or files; show only the last four digits back.
Do not save downloaded returns or notices beyond the current task unless the user asks.

## Reply

Answer in the user's language, short.
First line: whether the e-PAN request went through or why not. Then the acknowledgement number and next action.

## Sources

https://www.incometax.gov.in/iec/foportal/
