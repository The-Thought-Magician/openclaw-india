---
name: in-ap-welfare-pmay-housing
description: Check AP housing (PMAY-NTR) beneficiary status on the official portal (PMAY, AP housing, house sanction, illu, beneficiary status).
metadata:
  {
    "openclaw": { "emoji": "🏠", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-ap-telangana",
        "access": "browser_login",
        "languages": ["te", "en"],
        "users": ["bpl families"],
        "evidence": "https://www.deccanchronicle.com/southern-states/telangana/aps-mana-mitra-whatsapp-governance-platform-expands-to-offer-1126-govt-services-1969248",
        "checked": "2026-12-19",
      },
  }
---

# AP housing (PMAY-NTR) status

## When to use

- "Illu sanction ayinda"
- "Mera PMAY ghar sanction hua kya?"
- "Check my AP housing beneficiary status"

## What you need

The beneficiary or application details the portal asks for. Never ask for a full Aadhaar number.

## Steps

1. The old host apsthl.ap.gov.in does not resolve, and I have not confirmed the current AP housing portal.
2. Ask the user for the portal link on their sanction letter, or point them to the village or ward secretariat. Use only an official gov domain and say you could not confirm it.
3. Once on the official portal in the OpenClaw browser, find the beneficiary status option and enter only the fields it asks for.
4. Read the sanction, stage and payment status shown.
5. If a captcha or OTP appears, stop and ask the user to type it; never guess it. If the page is down, times out or looks different from this description, tell the user, share the link, and ask them to check the official page or try later.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's details after the task.

## Reply

Answer in the user's language. First line: sanction and stage. Then payments shown, then the next action. Say the portal link must be checked on the official source.

## Sources

https://www.deccanchronicle.com/southern-states/telangana/aps-mana-mitra-whatsapp-governance-platform-expands-to-offer-1126-govt-services-1969248
