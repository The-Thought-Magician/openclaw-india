---
name: in-pmkisan-new-registration
description: Check PM-Kisan eligibility, prepare documents and fill the new farmer registration form with approval (PM Kisan, kisan yojana, new registration, e-KYC).
homepage: https://pmkisan.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🌾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi", "mr", "pa"],
        "users": ["farmers"],
        "evidence": "https://pmkisan.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Register for PM-Kisan

## When to use

- "PM Kisan me naam kaise juda"
- "mujhe kisan yojana me register karna hai"
- "Can I register for PM-Kisan as a new farmer?"

## What you need

The farmer's Aadhaar number, mobile number linked to Aadhaar, bank account number with IFSC, state, district, village, and land record details (khasra/khatauni or survey number).
Ask for anything missing before opening the portal.

## Steps

1. Ask the user the basics: state, whether the land is in their name, and whether the bank account is linked to Aadhaar. Tell them the official page decides eligibility; do not promise approval.
2. Open https://pmkisan.gov.in/ and go to Farmers Corner, then New Farmer Registration.
3. Choose Rural or Urban farmer, enter the Aadhaar number, the mobile number and the state shown on the page, and let the user type the captcha.
4. Ask the user to enter the OTP themselves. Fill the form fields the portal shows: name, bank IFSC and account, land details, category. Take every value from what the user told you.
5. Show the filled form to the user and wait for approval before the final submit.
6. After submit, tell the user that state land-record verification is done by state officers, so approval is not instant. Show how to check Beneficiary Status on the same portal.
7. If the portal rejects the Aadhaar or land record, do not retry in a loop. Tell the user to visit the village revenue officer or the local agriculture office, or use the grievance option on the portal.
8. If a captcha, OTP or login screen appears, stop and ask the user to enter it themselves. If the page is down, shows an error or no longer matches these steps, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep ration card, application or enrolment numbers after the task unless the user asks.

## Reply

Answer in the user's language, short, with the key fact first (status, list or answer), then the next action.
Say plainly when you could not confirm something and link the official page.

## Sources

https://pmkisan.gov.in/
