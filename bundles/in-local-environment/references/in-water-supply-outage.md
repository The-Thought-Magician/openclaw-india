---
name: in-water-supply-outage
description: Find water supply timings and the complaint route for your city water board when tap water stops (paani nahi aa raha, DJB, BWSSB, HMWSSB, jal board).
homepage: https://bwssb.karnataka.gov.in/
metadata:
  {
    "openclaw": { "emoji": "🚰", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "local-environment",
        "access": "browser_login",
        "languages": ["hi", "en", "kn", "te"],
        "users": ["rwas", "urban residents"],
        "evidence": "https://djb.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Water supply schedule and outage

## When to use

- "paani nahi aa raha, complaint kahan karein"
- "Water supply timing for my area and how do I complain about no water?"
- "Mere area me paani ka pressure kam hai, jal board ko kaise batayein?"

## What you need

The city (Delhi, Bengaluru, Hyderabad or other) and the area or locality.
For a complaint: the user's consumer or connection number from a water bill, and the user's own login on the board's portal.
If the city is not given, ask for it.

## Steps

1. Pick the board for the city: Delhi Jal Board https://djb.gov.in/ , BWSSB (Bengaluru) https://bwssb.karnataka.gov.in/ , or HMWSSB (Hyderabad).
   For HMWSSB no link is on file here; ask the user for their bill or search for the board's official page and confirm it is a gov.in or telangana.gov.in site.
   For any other city, ask for the city's water body and use only its official site.
2. Open the board's home page in the OpenClaw browser and look for the menu items on supply timings, notices or outages, and for "Complaint" or "Grievance".
   Page names change, so read the live menu instead of guessing a path.
3. Read any notice for the user's area: planned shutdown dates, tanker arrangements, pipeline repair.
   Report only what the page says; do not guess timings.
4. If the user wants to complain, ask them to log in on the board's portal themselves, then open the complaint form.
   Fill the fields the form asks for, usually connection number, address, and complaint type such as no supply, low pressure or dirty water.
5. Show the filled form to the user and follow the Approval section before submitting.
   After submission, read back the complaint number and give it to the user.
6. If there is a captcha or OTP, ask the user to type it. If the site is down, or the page has changed so the form cannot be found, say so and give the board's home page link and ask the user to check the helpline listed there.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the user's login password, OTP or connection number after the task; keep the complaint number only if the user agrees.

## Reply

Reply in the user's language, short.
First line: the supply timing or notice found for the area, or "no notice found".
Then the complaint number if one was filed, and the next action, such as when to follow up on the board's portal.

## Sources

https://djb.gov.in/
https://bwssb.karnataka.gov.in/
