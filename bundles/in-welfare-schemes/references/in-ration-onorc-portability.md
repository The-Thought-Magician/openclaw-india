---
name: in-ration-onorc-portability
description: Draw ration in another state with One Nation One Ration Card and find a fair price shop near you (ONORC, IMPDS, migrant ration, Mera Ration).
homepage: https://impds.nic.in/
metadata:
  {
    "openclaw": { "emoji": "🧳", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "welfare-schemes",
        "access": "browser_login",
        "languages": ["hi", "bn", "or"],
        "users": ["migrant-workers"],
        "evidence": "https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=2335306",
        "checked": "2026-12-19",
      },
  }
---

# Take ration in another state (ONORC)

## When to use

- "main Delhi me hoon, apna rashan kaise lun"
- "ONORC kya hai, dusre rajya me ration kaise milega"
- "How do I get my ration while working in another state?"

## What you need

The user's home state, Aadhaar-linked ration card details, the city where they now live, and the family members present.

## Steps

1. Explain: under ONORC a beneficiary with an Aadhaar-seeded card can draw ration at any fair price shop with biometric verification.
2. Check that the card has Aadhaar seeding done; if not, point to `in-ration-aadhaar-seeding`.
3. Open https://impds.nic.in/ (IMPDS portal) or the Mera Ration app to find the fair price shops in the new city.
4. Tell the user to go to the shop with the ration card number or Aadhaar; the dealer verifies by fingerprint.
5. Tell the user the grain quantity comes from their home state entitlement; the shop shows it on the machine.
6. If the portal is down or has changed, link https://nfsa.gov.in/ and ask the user to check with the local supply office.
7. If a captcha, OTP or login screen appears, stop and ask the user to enter it themselves. If the page is down, shows an error or no longer matches these steps, say so, do not guess, and send the user to the linked official page to check.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep ration card, application or enrolment numbers after the task unless the user asks.

## Reply

Answer in the user's language, short, with the key fact first (status, list or answer), then the next action.
Say plainly when you could not confirm something and link the official page.

## Sources

https://impds.nic.in/
https://nfsa.gov.in/
https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=2335306
