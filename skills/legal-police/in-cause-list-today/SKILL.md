---
name: in-cause-list-today
description: Check whether a case is listed today and the court number and serial from the eCourts or High Court cause list (cause list, aaj ki tareekh, court room)
homepage: https://services.ecourts.gov.in/ecourtindia_v6/
metadata:
  {
    "openclaw": { "emoji": "📅", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "legal-police",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["lawyers", "litigants"],
        "evidence": "https://www.drishtiias.com/daily-updates/daily-news-analysis/digital-transformation-of-indian-judiciary/print_manually",
        "checked": "2026-12-19",
      },
  }
---

# Today's cause list

## When to use

- "Aaj mere case ki date hai kya? Court room kaun sa?"
- "Is my case listed today?"
- "Kal ki cause list mein mera case hai?"

## What you need

The court and complex, the date, and the case number or party name or CNR. For a High Court, the user's High Court name. The user must be present for the captcha.

## Steps

1. Open the browser on the user's machine at https://services.ecourts.gov.in/ecourtindia_v6/ and choose Cause List; for a High Court use that High Court's own official site, which the user names or you find from the eCourts links.
2. Select state, district, court complex and court name, choose the date, and choose civil or criminal.
3. If a captcha shows, ask the user to type it, or to send it in chat for this one use; never try to bypass it. Press the show button only after the user confirms.
4. Search the list for the user's case. Report the court number or hall, the judge, the serial number and the item or stage.
5. If the case is not on the list, say so and suggest checking the case status page for the next date (`in-case-status-cnr`).
6. Lists can change during the day; tell the user to confirm at the court notice board.
7. If the portal is down or slow, say so, give the link and ask the user to try later. If the page layout has changed, describe what you see and ask the user to confirm before you go on.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Keep only what the user asks you to remember. Never store full Aadhaar, PAN, bank account or card numbers; show only the last four digits back.

## Reply

Reply in the user's language, short, with the key fact first, then the next action. Say plainly that this is an explanation of the official process, not legal advice, and point to a lawyer or the District Legal Services Authority for decisions.

## Sources

https://services.ecourts.gov.in/ecourtindia_v6/
