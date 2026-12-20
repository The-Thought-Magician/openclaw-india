---
name: in-amarnath-health-certificate
description: Explain the Amarnath Yatra Compulsory Health Certificate and check a doctor's certificate the user sends (Amarnath CHC, medical certificate, SASB).
homepage: https://jksasb.nic.in
metadata:
  {
    "openclaw": { "emoji": "🩺" },
    "india":
      {
        "area": "pilgrimage-religion",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["elders", "families", "pilgrims"],
        "evidence": "https://jksasb.nic.in",
        "checked": "2026-12-19",
      },
  }
---

# Amarnath compulsory health certificate

## When to use

- "Amarnath ka medical certificate kahan banwaye"
- "Is my Amarnath health certificate filled correctly?"
- The user sends a photo or PDF of a filled certificate.

## What you need

The certificate photo or PDF if the user already has one. If not, ask the pilgrim's age and whether any heart, lung, blood pressure or sugar condition applies, so you can explain what to tell the doctor.

## Steps

1. Open https://jksasb.nic.in with `web_fetch` and look for the Compulsory Health Certificate (CHC) format and the list of authorised doctors or hospitals. The site's homepage did not show the format when this skill was written, so say so if you cannot find it.
2. If the user sent a certificate, read it and list each field: pilgrim name, age, doctor's name and registration, hospital, date, fitness statement, signature and stamp. Flag any field that is blank or unreadable.
3. Compare the dates with the yatra year in the SASB notices. Notices marked as historical or for a past year do not apply; tell the user to wait for the new year's notice.
4. Explain that the Shrine Board decides the format and who may sign. Do not say whether the pilgrim is medically fit; send medical questions to the doctor.
5. If the site is down, changed or has no certificate format, link https://jksasb.nic.in and ask the user to check it directly.

## Privacy

Do not keep medical details, doctor registration numbers or ID numbers from the certificate. Never store full Aadhaar, PAN, passport, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language.
First line: whether the certificate looks complete or which fields are missing. Then the next step, for example "Get the blank field signed and stamped". Keep medical advice out.

## Sources

https://jksasb.nic.in
