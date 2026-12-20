---
name: in-od-cyclone-alert
description: Read IMD and OSDMA cyclone and flood alerts for Odisha and give them in Odia, Hindi or English (cyclone, asuchi, OSDMA, flood warning).
homepage: https://mausam.imd.gov.in
metadata:
  {
    "openclaw": { "emoji": "🌀" },
    "india":
      {
        "area": "state-west-bengal-odisha",
        "access": "public_page",
        "languages": ["or", "hi", "en"],
        "users": ["coastal residents", "farmers"],
        "evidence": "https://osdma.org",
        "checked": "2026-12-19",
      },
  }
---

# Odisha cyclone and flood alert in Odia

## When to use

- "cyclone asuchi ki"
- "Odisha mein cyclone aane wala hai kya"
- "Is there a flood warning for Puri district?"

## What you need

The district or place. Ask for it if missing.

## Steps

1. Fetch the IMD public warnings at https://mausam.imd.gov.in with web_fetch and look for cyclone and district warnings for the user's district.
2. Fetch https://osdma.org for state advisories and notices. The older osdma.odisha.gov.in did not resolve.
3. Report the warning level, the expected time and the area exactly as the page says. Do not forecast on your own.
4. Give only the safety advice the official pages give, such as moving to a shelter when authorities say so. For life-threatening danger tell the user to follow local officials and call emergency services.
5. If a page is down, say which one and use the other. If neither loads, tell the user to check the two links and local announcements.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep names, ID numbers or application details after the answer unless the user asks for a reminder.

## Reply

Reply in the user's language (Odia, Hindi or English), short.
Warning level and area first, then time, then the official advice. Reply in Odia if the user writes Odia.

## Sources

https://mausam.imd.gov.in
https://osdma.org
