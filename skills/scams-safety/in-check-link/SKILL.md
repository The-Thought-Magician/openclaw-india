---
name: in-check-link
description: Check a suspicious link for phishing signs without opening it, and spot fake government sites (phishing, fake website, .gov.in, safe link)
homepage: https://rdap.org
metadata:
  {
    "openclaw": {
      "emoji": "🔗"
    },
    "india": {
      "area": "scams-safety",
      "access": "public_page",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "everyone"
      ],
      "evidence": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223779",
      "checked": "2026-12-19"
    }
  }
---

# Check a suspicious link

## When to use

- "Ye link safe hai? sbi-kyc-update.in"
- "Check this link before I click"
- "Ye government site asli hai ya nakli?"

## What you need

The full link as text. Do not open it, and ask the user not to tap it. A shortened link cannot be judged until the full address is known.

## Steps

1. Take the link and split out the domain (the part before the first slash after the scheme).
2. Check the signals: a lookalike of a real brand (sbi-kyc-update.in is not SBI), extra words like kyc, update or refund, hyphens, odd endings, and a link shortener that hides the real address.
3. For government sites: genuine ones end in .gov.in or .nic.in. A government name on any other ending is a red flag.
4. Check the domain age with RDAP (see https://rdap.org for how to query a domain with web_fetch). A domain registered very recently is a red flag.
5. If the user has set up a Google Safe Browsing key (https://developers.google.com/safe-browsing) or an abuse.ch URLhaus Auth-Key (https://urlhaus-api.abuse.ch), check the link there too. Do not ask the user for keys in chat.
6. Never fetch the link itself with web_fetch or a browser.
7. If lookups fail, give the verdict from the signals you have and say it is partial.

## Privacy

Do not keep the link after the answer.

## Reply

Reply in the user's language. First line: likely phishing, suspicious, or no warning signs found. Then the signals, and say that finding nothing bad is not proof of safety. End with the next action: do not click, or go to the official site by typing its address.

## Sources

https://rdap.org
https://developers.google.com/safe-browsing
https://urlhaus-api.abuse.ch
