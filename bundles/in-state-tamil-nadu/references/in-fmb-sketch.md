---
name: in-fmb-sketch
description: Fetch the Tamil Nadu FMB (field measurement book) sketch for a survey number from the e-Services portal (FMB map, A-register, survey sketch).
homepage: https://eservices.tn.gov.in/eservicesnew/
metadata:
  {
    "openclaw": { "emoji": "🗺️", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-tamil-nadu",
        "access": "browser_login",
        "languages": ["ta", "en"],
        "users": ["buyers", "farmers"],
        "evidence": "https://eservices.tn.gov.in/eservicesnew/aboutthisportal.html",
        "checked": "2026-12-19",
      },
  }
---

# Get an FMB field sketch

## When to use

- "FMB map venum"
- "எனது நிலத்தின் FMB வரைபடம் பார்க்க வேண்டும்"
- "Get the FMB sketch for survey number 120/2 in my village"

## What you need

District, taluk, village and survey number with sub-division, from the user or from a patta they sent.

## Steps

1. Open https://eservices.tn.gov.in/eservicesnew/ in the OpenClaw browser. If the page does not load, is down, or looks different from this description, tell the user, share the link, and ask them to check the official page later; do not guess its contents. The portal is described at https://eservices.tn.gov.in/eservicesnew/aboutthisportal.html.
2. Find the land records section and the option named View Image Details for the FMB sketch. If the menu differs, read the on-screen options and ask the user which one matches.
3. Choose district, taluk and village, then enter the survey number and sub-division. If a captcha appears, ask the user to type it themselves. If an OTP is sent to the user's phone, ask the user to type it or send it in chat for this one use; never reuse it.
4. If a fee or payment page appears, show the amount to the user and stop; the user pays themselves.
5. Save the sketch to the user's machine only if they asked. Describe what it shows: survey number, boundaries and shape. Do not give the area or measurements unless printed on the sketch.
6. If nothing is found, ask the user to check the sub-division number and spelling of the village, and try once more.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, captcha text or uploaded document contents after the task.

## Reply

Reply in Tamil or English as the user writes. First line: whether the sketch was found for that survey number. Then what it shows and the next action.

## Sources

https://eservices.tn.gov.in/eservicesnew/
https://eservices.tn.gov.in/eservicesnew/aboutthisportal.html
