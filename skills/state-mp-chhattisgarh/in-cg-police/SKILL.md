---
name: in-cg-police
description: Guide FIR, police verification and lost report services on the Chhattisgarh Police portal (CG police verification, FIR, lost report)
homepage: https://cgpolice.gov.in/
metadata:
  {
    "openclaw": { "emoji": "👮", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-mp-chhattisgarh",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["everyone"],
        "evidence": "https://mppolice.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Chhattisgarh Police citizen services

## When to use

- "CG police verification kaise karwayen"
- "Chhattisgarh me lost report kaise darj karein"
- "How do I file an online complaint with CG Police?"

## What you need

What the user needs: FIR or complaint, character or police verification, or a lost-item report. Also the district and the user's login if the portal asks for it.

## Steps

1. Open https://cgpolice.gov.in/ in the OpenClaw browser and find the citizen services section.
2. Pick the service that matches: complaint or FIR, verification, or lost report. Read the page's own instructions and list the documents and fields it asks for.
3. Help the user fill the form from details they give. Do not make up incident facts; the user states what happened.
4. After submission, note the acknowledgement or reference number the page shows and tell the user to keep it.
5. For an emergency, tell the user to call the police on the number shown on the official page, not to use this skill.
6. If a captcha or OTP appears, stop and ask the user to type it in the browser or send it in chat for this one use; never guess it.
7. If the page is down, slow or looks different from these steps, do not retry in a loop: tell the user, give the link, and suggest trying later or checking the linked official page.
8. Never invent a fee, deadline or helpline number; if the page does not show it, say to check the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers, or login details, in memory or files; show only the last four digits back.
Keep only what the user agrees to for a reminder.

## Reply

Answer in the user's language, short.
First line: the key fact (status, amount, date or result), then the next action.
Say when the answer comes from a page you could not open or read.

## Sources

https://cgpolice.gov.in/
https://mppolice.gov.in/
