---
name: in-shop-establishment-licence
description: Apply for or renew your state Shop and Establishment registration on the state labour portal (Shop Act licence, gumasta, shop licence).
homepage: https://mahakamgar.maharashtra.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🏬", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en", "mr", "ta"],
        "users": ["kirana owners", "shopkeepers"],
        "evidence": "https://mahakamgar.maharashtra.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Shop and Establishment licence

## When to use

- "Shop Act licence kaise banta hai"
- "Renew my shop licence in Maharashtra."
- "Gumasta licence ke liye kya documents lagte hain?"

## What you need

The state, the shop name and address, the owner's identity and address proof, number of employees, business type, and the old registration number for renewal.
For the portal: the user's own login.

## Steps

1. Ask for the state. The Shop and Establishment Act is a state law and each state has its own portal and fees, with no common API. For Maharashtra, the labour portal is https://mahakamgar.maharashtra.gov.in/; that portal was not opened for this skill, so read it before relying on it.
2. For any other state, ask the user for the official state labour department link, or search for it and confirm the site is a .gov.in page. Do not invent a link.
3. Read the portal's registration or renewal page and list the documents and fees it shows. Quote them from the page.
4. If the user wants help applying, open the portal in the browser with the user logged in and fill only what the user gave. Leave unknown fields and ask.
5. The user types the OTP and captcha. If the portal is down or the layout changed, describe it and ask the user.
6. Stop at the final review or payment page. Show the application and follow the Approval rule.
7. Give the acknowledgement or application number and tell the user to note the renewal date.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep identity numbers or the shop owner's documents.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Say what is needed and the status first, then the next step.

## Sources

https://mahakamgar.maharashtra.gov.in/
