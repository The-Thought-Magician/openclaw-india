---
name: in-loan-offer-scam-check
description: Check whether a loan app or offer is genuine or a scam: fake loan apps, advance-fee demands, non-RBI lenders (loan app fraud, RBI, Sachet).
homepage: https://www.rbi.org.in/
metadata:
  {
    "openclaw": { "emoji": "🛡️" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["all low-literacy users", "kirana owners", "shopkeepers"],
        "evidence": "https://sachet.rbi.org.in/",
        "checked": "2026-12-19",
      },
  }
---

# Check a loan offer for scams

## When to use

- "Ye app 2 lakh loan deta hai, sahi hai?"
- "Someone asked me for Rs 5,000 fee before giving my loan. Is this real?"
- The user forwards an SMS, WhatsApp message or app link offering a loan.

## What you need

The offer: a screenshot, message text, app name or link, and the lender name.
Do not ask the user to click the link. Do not open it yourself.

## Steps

1. Read the offer. List the warning signs: a fee or "insurance" demanded before the loan, pressure to act today, no written loan terms, a request for UPI PIN, OTP, card details or remote-screen apps, contacts or gallery permission, and a private number instead of a registered office.
2. Look up the lender on https://sachet.rbi.org.in/ and on https://www.rbi.org.in/ (lists of regulated banks and NBFCs). There is no API, so open the pages with web_fetch or ask the user to search the name there.
3. If the lender is not found on an RBI list, say "not found on the official lists I checked" and that this is a strong warning. Do not call it a scam in writing as a fact; say it shows the signs of one.
4. Tell the user to send no money and no OTP, uninstall the app if already installed, and not to share contacts. If money is lost, point to the National Cyber Crime Reporting Portal at https://cybercrime.gov.in/ and the bank; check the page for the current helpline.
5. If the user is under pressure or has already paid, stay calm and give these steps first.

## Privacy

Do not store the message sender's number or any OTP the user shows. Ask the user to hide card and account numbers in screenshots.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Start with the verdict in plain words (looks unsafe, or found on the RBI list), then the reasons, then what to do now.

## Sources

https://sachet.rbi.org.in/
https://www.rbi.org.in/
https://cybercrime.gov.in/
