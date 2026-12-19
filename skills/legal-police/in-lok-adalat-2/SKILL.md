---
name: in-lok-adalat-2
description: Find upcoming Lok Adalat dates and how to list a case or challan for settlement through NALSA or the DLSA (Lok Adalat, challan settlement)
homepage: https://nalsa.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🕊️",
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
        "borrowers",
        "drivers",
        "litigants"
      ],
      "evidence": "https://pib.gov.in/PressReleasePage.aspx?PRID=2238788",
      "checked": "2026-12-19"
    }
  }
---

# Lok Adalat dates and filing

## When to use

- "Lok Adalat kab hai? Challan settle karna hai"
- "When is the next Lok Adalat in my district?"
- "Bank loan case Lok Adalat mein kaise lagwayen?"

## What you need

The district and state, the type of matter (traffic challan, bank recovery, cheque case, family, motor accident), and the case or challan number if any.

## Steps

1. Ask the district, state and the type of matter.
2. Open https://nalsa.gov.in/ in the OpenClaw browser and find the Lok Adalat information. District Legal Services Authority pages are static and there is no API, so dates may be listed on the district page or on a court notice board.
3. Read the next Lok Adalat date and venue if shown. If not shown, say so and ask the user to call or visit the DLSA office in their district court.
4. Explain the process: pending cases can be referred by the court or the user can apply to the DLSA; pre-litigation matters can also be taken up. An award passed by a Lok Adalat is final and no appeal lies, so the user should be sure before agreeing.
5. For a traffic challan, ask the user to check whether it is listed for the camp and to bring the challan, the vehicle papers and ID.
6. If the page is down or has changed, give the DLSA route and the NALSA link.
7. Do not promise any discount or waiver.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep challan or case numbers after the chat. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language. First line: next date and venue, or that it is not published. Then the papers to bring and how to list the matter.

## Sources

https://nalsa.gov.in/
https://pib.gov.in/PressReleasePage.aspx?PRID=2238788
