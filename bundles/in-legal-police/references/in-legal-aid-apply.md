---
name: in-legal-aid-apply
description: Prepare a free legal aid application for the District or State Legal Services Authority (free lawyer, DLSA, NALSA, legal aid)
homepage: https://nalsa.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🤝",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "legal-police",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "poor",
        "prisoners",
        "women"
      ],
      "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2238788",
      "checked": "2026-12-19"
    }
  }
---

# Apply for free legal aid

## When to use

- "Free lawyer ke liye application likhna hai"
- "I need a free lawyer, how do I apply to DLSA?"
- "Muft vakil ke liye DLSA mein arzi kaise dein?"

## What you need

The user's name, address, the case or matter, the court, and why they qualify (for example woman, SC/ST, low income, in custody).
Phone number for the authority to call back.

## Steps

1. Run `in-legal-aid-eligibility` first if the user has not checked eligibility.
2. Ask for the case details: court, case number if any, the other side, and the stage.
3. Draft a short application to the Secretary, District Legal Services Authority (or the State or High Court Legal Services Committee for those courts), stating facts, the ground of eligibility and the request for a lawyer.
4. Open https://nalsa.gov.in/ in the OpenClaw browser and look at the e-Services list (LSMS portal, online mediation). The exact online application flow is not confirmed, so tell the user the sure route is the DLSA office in their district court complex; the authority's address is on the NALSA site.
5. If the user wants to try an online form, let them log in and enter any OTP and captcha themselves.
6. If the portal is down or has changed, give the printed application to carry to the DLSA.
7. Tell the user that legal aid is free for those who qualify and that nobody may charge for the application.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep case details, caste certificates or income proof after the chat. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language, in simple words. First line: where to submit. Then the draft application and the papers to carry. This is information about the official process, not legal advice; for a decision, point to the DLSA, NALSA or a lawyer.

## Sources

https://nalsa.gov.in/
https://pib.gov.in/PressReleasePage.aspx?PRID=2238788
