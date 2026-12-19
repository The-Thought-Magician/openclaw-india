---
name: in-pmkisan-installment-status
description: Check whether the next PM-Kisan Rs 2,000 installment is paid or stuck and why (PM Kisan status, Know Your Status, kist, eKYC).
homepage: https://pmkisan.gov.in/BeneficiaryStatus_New.aspx
metadata:
  {
    "openclaw": { "emoji": "💸", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["en", "hi", "mr", "te"],
        "users": ["farmers"],
        "evidence": "https://www.angelone.in/news/government-schemes/pm-kisan-23rd-instalment-not-received-check-status-fix-ekyc-and-raise-complaint-to-get-2-000-instalment",
        "checked": "2026-12-19",
      },
  }
---

# PM-Kisan installment status

## When to use

- "PM Kisan ka paisa kab aayega?"
- "मेरी किस्त क्यों नहीं आई"
- "Check my PM-Kisan installment status"

## What you need

The registration number or the mobile number used in PM-Kisan. The user types the captcha and any OTP. There is no open API.

## Steps

1. Open https://pmkisan.gov.in/BeneficiaryStatus_New.aspx in the OpenClaw browser and use Know Your Status.
2. Enter the registration number, or use the page's option to find it by mobile number. Ask the user to type the captcha and any OTP themselves.
3. Read each installment shown with its payment status and date, and any flags such as eKYC, land seeding or Aadhaar bank seeding.
4. If a flag shows eKYC pending, point to the in-pmkisan-ekyc-fix skill. If it shows a name or bank mismatch, point to the in-pmkisan-name-mismatch skill.
5. If the installment is not yet paid and no flag is shown, say the page shows nothing wrong and that release dates are announced officially; suggest the grievance route in the in-pmkisan-grievance skill if it stays unpaid.
6. For Maharashtra, the state portal https://nsmny.mahait.org may show related state scheme details; open it only if the user asks.
7. If a captcha or OTP appears, stop and ask the user to type it in the browser themselves; never guess or bypass it.
8. If the portal is down, slow or the page looks different from these steps, do not guess: tell the user, give the official link and ask them to try later or check the page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.


## Reply

Answer in the user's language, short, with the key fact first, then the next action.


## Sources

https://pmkisan.gov.in/BeneficiaryStatus_New.aspx
https://nsmny.mahait.org
https://www.angelone.in/news/government-schemes/pm-kisan-23rd-instalment-not-received-check-status-fix-ekyc-and-raise-complaint-to-get-2-000-instalment
