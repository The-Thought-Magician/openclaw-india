---
name: in-eb-complaint
description: Register a power cut or billing complaint with TNPDCL and track it (EB complaint, Minnagam, power outage, mintadai).
homepage: https://www.tnebltd.gov.in/cgrfonline/
metadata:
  {
    "openclaw": { "emoji": "⚡", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-tamil-nadu",
        "access": "browser_login",
        "languages": ["ta", "en"],
        "users": ["households", "shopkeepers"],
        "evidence": "https://www.dtnext.in/explainer/dt-next-guide-high-eb-bill-power-cut-heres-your-complete-guide-to-tnpdcl-services-complaints-and-bill-payment",
        "checked": "2026-12-19",
      },
  }
---

# Power cut or EB complaint

## When to use

- "Current illa, complaint pannu"
- "மின்தடை புகார்"
- "Current illa, complaint pannu. மின்தடை புகார்"
- The user sends a document or screenshot about this task.

## What you need

The service connection number, the area, the problem (outage, billing) and when it started.
If something is missing, ask for it before starting.

## Steps

1. Tell the user the channels named in the DT Next guide: Minnagam 94987 94987 or 1912, the TNEB app, and the local section office. Check the guide before quoting numbers.
2. Help the user write the complaint: connection number, address, issue, start time.
3. There is no open API. Ask the user to call or use the app, then note the complaint number they receive.
4. If unresolved, explain the CGRF route at https://www.tnebltd.gov.in/cgrfonline/ and offer the skill in-eb-cgrf.
5. If the page is down, slow or looks different from these steps, tell the user, give the link and ask them to try later or visit the local office.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, passwords or document photos after the task.

## Reply

Reply in the user's language (Tamil, English or Tanglish), short.
Put the key fact first (status, amount, due date or answer), then the next action.
If you could not confirm something on the official page, say so and give the link.

## Sources

https://www.tnebltd.gov.in/cgrfonline/
https://www.dtnext.in/explainer/dt-next-guide-high-eb-bill-power-cut-heres-your-complete-guide-to-tnpdcl-services-complaints-and-bill-payment
