---
name: in-pm-kisan-credit
description: Explain a PM-KISAN instalment credit or failure, check beneficiary status with captcha and OTP typed by the user (kisan ki kist, PM Kisan status, 2000)
homepage: https://pmkisan.gov.in/BeneficiaryStatus_New.aspx
metadata:
  {
    "openclaw": { "emoji": "🌾", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "upi-payments",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["farmers"],
        "evidence": "https://pmkisan.gov.in/BeneficiaryStatus_New.aspx",
        "checked": "2026-12-19",
      },
  }
---

# PM-KISAN instalment credit explained

## When to use

- "kisan ki kist"
- "Has my PM-KISAN instalment been credited?"
- "PM Kisan ka paisa kyon nahi aaya?"

## What you need

The user's registration number or mobile number, the bank SMS if there is one.
The page needs no login, only a captcha and an OTP typed by the user.

## Steps

1. If the user sends a bank SMS, read the amount, date and the sender text. Say whether it is a credit and whether it mentions PM-KISAN.
2. Open https://pmkisan.gov.in/BeneficiaryStatus_New.aspx in the OpenClaw browser. This is the Know Your Status page.
3. Enter the registration number or mobile as the user gives it. Ask the user to type the captcha and the OTP.
4. Read the status shown: payment status, instalment, and any note about e-KYC, Aadhaar seeding or bank account.
5. If the status shows a failure or pending note, tell the user what the page says and to contact the local agriculture office or the helpline listed on the portal. Do not make up fixes.
6. If the page is down or changed, tell the user to try again later and give the link.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep full account, card, Aadhaar or PAN numbers, UPI IDs or phone numbers from what the user sends; show only the last four digits back.

## Reply

Reply in the user's language, simple. First line: credited or not, and which instalment. Then what to do if there is a problem.

## Sources

https://pmkisan.gov.in/BeneficiaryStatus_New.aspx
