---
name: in-bihar-land-records
description: Look up Bihar jamabandi, khata and khesra plot details on Bihar Bhumi by district, anchal and mauza (jamabandi, khatiyan, land record).
homepage: https://biharbhumi.bihar.gov.in
metadata:
  {
    "openclaw": { "emoji": "📜", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["farmers", "landowners", "rural"],
        "evidence": "https://biharbhumi.bihar.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Check Bihar land records (jamabandi, khatiyan)

## When to use

- "meri zameen ka jamabandi dekhna hai"
- "khesra number se khata nikalo"
- "Khesra number se meri zameen ka khata nikalo"

## What you need

District, anchal, halka or mauza, and a khata, khesra or owner name. A photo of an old receipt helps find these.
If something is missing, ask for it before starting.

## Steps

1. Open https://biharbhumi.bihar.gov.in, the Bihar Bhumi portal. There is no open API, so use the page.
2. Choose the option to view jamabandi or land details. Select district, anchal and mauza in order, then enter khata, khesra or name as the page allows.
3. The page shows a captcha: ask the user to type it. If it fails, retry once and then ask for a fresh captcha.
4. Read out owner names, khata, khesra, area and any remark exactly as shown, and say the copy on the portal is for information.
5. If the page is down, times out or looks different from these steps, do not guess another address: say so, read what the page shows, and ask the user to try later or check the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or passwords, in memory or files; show only the last four digits back.
Keep only what the user asks you to remember, such as an application number.

## Reply

Answer in the user's language, short.
First line: the key fact (status, amount, due date or eligibility).
Then the next action. If you are unsure of a detail, say to check the official page linked below.

## Sources

https://biharbhumi.bihar.gov.in
