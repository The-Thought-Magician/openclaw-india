---
name: in-trade-licence-local
description: Find your city or town body's trade licence rules and renew it on the local portal (trade licence, nagar nigam, nagar palika, dukaan licence).
homepage: https://www.gst.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🏪", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "small-business",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["kirana owners", "shopkeepers"],
        "evidence": "https://www.gst.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Municipal trade licence

## When to use

- "nagar nigam ka trade licence"
- "How do I renew my shop trade licence in my city?"
- The user sends an old licence or a notice and asks what to do.

## What you need

The city or town, the type of business, the old licence number if any, and whether this is new or renewal.
If the user sends the old licence or a notice, read it.

## Steps

1. Ask for the city. Trade licence rules and portals differ by city and state and have no common API. Do not assume a portal.
2. Find the city's official municipal corporation or council website through its government page. Confirm it is the official site (ends in gov.in or nic.in or is linked from the state site) before using it. If unsure, tell the user to open the city office page themselves.
3. Open the trade licence or licence service page. Read the required documents, fee and renewal period on that page. Say them as shown there, and say to check the page again before paying.
4. With the user logged in on their own machine, fill only the fields the user confirmed: business name, address, licence number, category. Stop at the preview page.
5. If a captcha or OTP appears, ask the user to type it. If the page is down or the layout has changed, say so and give the office address or counter option the site lists.
6. If the user sent a notice, read the due date and amount and explain what the notice says.
7. GST registration is separate; the GST page is only for the user's GST details at https://www.gst.gov.in/ .

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep licence copies, login passwords or ID numbers. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language. First line: the portal and whether renewal is possible online. Then documents and fee as shown on the official page. End with the next action.

## Sources

https://www.gst.gov.in/
