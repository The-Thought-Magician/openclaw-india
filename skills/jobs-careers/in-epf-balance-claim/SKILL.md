---
name: in-epf-balance-claim
description: Guide to check EPF balance and passbook, activate UAN and file a withdrawal claim on the EPFO member portal (PF balance, UAN, passbook, PF withdrawal).
homepage: https://unifiedportal-mem.epfindia.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "💰",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "jobs-careers",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "job switchers",
        "salaried workers"
      ],
      "evidence": "https://unifiedportal-mem.epfindia.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Check EPF balance and claim

## When to use

- "Mera PF balance kaise check karu?"
- "UAN activate karna hai, steps batao"
- "PF withdrawal claim kaise file karte hain"

## What you need

The user's UAN and what they want: activate UAN, see balance, or claim. The user needs the mobile number linked to the UAN. Ask which of the three.

## Steps

1. Open https://unifiedportal-mem.epfindia.gov.in/ in the browser (reachable on 2026-12-19). There is no public API for individuals; use the member portal.
2. To activate the UAN, use the portal's activate option. It asks the UAN, Aadhaar or name details and an OTP on the linked mobile. The user types the OTP and captcha.
3. To see the balance, the user logs in and opens the passbook. Read the closing balance and the last entries. If entries are missing, say the employer may not have deposited yet.
4. For a claim, open the Online Services area for claim. Check KYC (Aadhaar, bank, PAN) is verified first; if not, tell the user to complete KYC.
5. Read which claim type the user is eligible for as the portal shows it. Take the claim form step by step. Do not decide the reason; the user chooses.
6. If a captcha or OTP appears, stop and ask the user to type it; never guess or bypass it.
7. Show the user the claim type, amount if shown and bank account (last four digits), and wait for yes before submitting.
8. If the page is down, slow or looks different from these steps, tell the user, give the linked official page, and ask them to try later or follow what the page now shows.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Do not keep the UAN password, OTP or the full bank account number. Show only the last four digits of bank and Aadhaar numbers.

## Reply

Reply in the user's language, short. First line: the balance or the claim status. Then the next action.

## Sources

https://unifiedportal-mem.epfindia.gov.in/
