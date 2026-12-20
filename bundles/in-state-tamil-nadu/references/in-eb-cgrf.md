---
name: in-eb-cgrf
description: Draft and guide an escalation to the TNPDCL Consumer Grievance Redressal Forum for unresolved billing or supply complaints (CGRF, EB complaint).
homepage: https://www.tnebltd.gov.in/cgrfonline/
metadata:
  {
    "openclaw": { "emoji": "⚖️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-tamil-nadu",
        "access": "browser_login",
        "languages": ["ta", "en"],
        "users": ["households", "small businesses"],
        "evidence": "https://www.dtnext.in/explainer/dt-next-guide-high-eb-bill-power-cut-heres-your-complete-guide-to-tnpdcl-services-complaints-and-bill-payment",
        "checked": "2026-12-19",
      },
  }
---

# EB consumer grievance forum complaint

## When to use

- "EB bill problem section office-la solve aagala, CGRF-la complaint pannanum"
- "மின் கட்டண பிரச்சனை CGRF குறை எப்படி"
- "EB bill problem section office-la solve aagala, CGRF-la complaint pannanum"
- The user sends a document or screenshot about this task.

## What you need

The service connection number, the earlier complaint number and date at the section office, the bill copy and a short description. The user files it.
If something is missing, ask for it before starting.

## Steps

1. Confirm the user already complained at the section office and has a complaint number. If not, point them to the skill in-eb-complaint first.
2. Draft a short complaint: connection number, issue, dates, earlier complaint number, relief wanted. Show it to the user.
3. Open https://www.tnebltd.gov.in/cgrfonline/ in the OpenClaw browser. This page was listed in an article but not opened by us, so tell the user if it differs.
4. Help fill the form from the draft. The user files and approves; do not submit before that.
5. If a captcha or OTP appears, stop and ask the user to type it; never guess or bypass it.
6. If the page is down, slow or looks different from these steps, tell the user, give the link and ask them to try later or visit the local office.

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
