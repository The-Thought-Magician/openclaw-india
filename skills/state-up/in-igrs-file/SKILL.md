---
name: in-igrs-file
description: File a UP Jansunwai (IGRS) grievance: draft the complaint, submit with approval and give the reference number (CM helpline, jansunwai, shikayat).
homepage: https://jansunwai.up.gov.in/
metadata:
  {
    "openclaw": { "emoji": "📣", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-up",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["elders", "everyone", "rural"],
        "evidence": "https://egov.eletsonline.com/2025/03/yogi-government-resolves-5-5-crore-grievances-in-eight-years/",
        "checked": "2026-12-19",
      },
  }
---

# File Jansunwai/IGRS grievance

## When to use

- "shikayat darj karni hai CM portal par"
- "Mujhe CM portal par complaint darj karni hai"
- "File a grievance on Jansunwai for my village road"

## What you need

What the problem is, who or which office it is about, the place (district, tehsil, village or ward) and any date or paper numbers.
The user's mobile for OTP login.

## Steps

1. Ask for the problem, the department and the place. Write a short draft in Hindi, with facts and dates only, and read it to the user.
2. Open https://jansunwai.up.gov.in/ in the OpenClaw browser, or tell the user to use the Jansunwai Samadhan app. Log in as the user. If an OTP is asked, tell the user it goes to their registered mobile and ask them to type it themselves or send it in chat for this one use.
3. Choose the complaint option, then the department, district and subject that fit. Paste the approved draft into the description field.
4. Show the user the full complaint and every field before submitting.
5. After submitting, read back the reference number shown and tell the user to save it; offer the `in-igrs-status` skill to track it.
6. If a captcha appears, show it to the user and ask them to type it or send the answer; never try to bypass it.
7. If the page is down, slow or looks different from these steps, say so, do not guess field names, and ask the user to try later or to follow the linked official page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Do not keep the complaint text after the chat unless the user asks.

## Reply

Answer in the user's language, short, with the key fact first: reference number first, then what was filed and how to track it.

## Sources

https://jansunwai.up.gov.in/
https://egov.eletsonline.com/2025/03/yogi-government-resolves-5-5-crore-grievances-in-eight-years/
