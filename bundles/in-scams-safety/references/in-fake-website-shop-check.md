---
name: in-fake-website-shop-check
description: Check if an online shop or website is genuine: domain age, safe browsing and fake store signs (fake website, sasta iPhone, online shopping fraud)
homepage: https://rdap.org
metadata:
  {
    "openclaw": {
      "emoji": "🛒"
    },
    "india": {
      "area": "scams-safety",
      "access": "public_page",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "everyone",
        "students"
      ],
      "evidence": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223779",
      "checked": "2026-12-19"
    }
  }
---

# Is this online shop genuine

## When to use

- "Sasta iPhone ka website sach hai?"
- "Is this online store legit?"
- The user pastes a shop link from an Instagram or WhatsApp ad.

## What you need

The website link. Ask whether any payment has been made.

## Steps

1. Extract the domain name from the link and write it back to the user.
2. Fetch the registration data with web_fetch from https://rdap.org/domain/<domain>, using only the domain name the user gave. Read the registration date. A site only days or weeks old selling luxury goods at deep discounts is a strong warning.
3. If a Safe Browsing key is set up in OpenClaw, check the domain against Google Safe Browsing. If no key is set, skip this step and say so.
4. Look at the page: no address or phone, copied product photos, prices far below market, only UPI or bank transfer payment, no return policy, a domain that imitates a known brand with an extra word.
5. Say that a clean result does not prove a shop is genuine. Suggest paying by cash on delivery or a card with buyer protection where possible.
6. If RDAP fails or returns no data for the domain, say so and rely on the other signs.
7. If money was already paid, give the national helpline 1930 and https://cybercrime.gov.in.

## Privacy

Do not keep payment details from the user.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short.
First line: likely fake, doubtful or no red flags found. Then the domain age and top two reasons.

## Sources

https://rdap.org
https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223779
