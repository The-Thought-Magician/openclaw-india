---
name: in-jh-scholarship
description: Check Jharkhand post-matric scholarship application and payment status on the e-Pass portal (scholarship status, e-Pass, students).
homepage: https://epass.jharkhand.gov.in
metadata:
  {
    "openclaw": { "emoji": "🎓", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "state-bihar-jharkhand",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["students"],
        "evidence": "https://www.publicservicesmap.in/states/jharkhand",
        "checked": "2026-12-19",
      },
  }
---

# Jharkhand scholarship status (post-matric, Jharkhand)

## When to use

- "scholarship ka status Jharkhand"
- "scholarship ka status Jharkhand"
- "Check my post-matric scholarship payment"

## What you need

The scholarship application or registration number, or the student name with date of birth and institute. The user logs in themselves if asked.

## Steps

1. The portal link comes from the state services listing and did not respond when last tested, so it may be moved or down. If it does not open, tell the user and point them to the listing at https://www.publicservicesmap.in/states/jharkhand to find the current official link.
2. Open https://epass.jharkhand.gov.in in the OpenClaw browser and find the student login or application status.
3. Ask the user to log in or enter the application number, and type any captcha or OTP themselves.
4. Read the application stage, any correction or rejection remark, and the payment status. Report them as shown.
5. If a correction is needed, tell the user what the remark says and that the institute or the portal flow does it; before any submit, show the changes and wait for yes (see Approval).
6. If the portal is down, shows a maintenance notice or times out, say so, do not retry in a loop, and ask the user to try later. If the page layout differs from these steps, read what is on screen, tell the user what changed, and follow the on-screen labels.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep student date of birth after the task.
Do not keep OTPs, passwords or captcha text after the task.

## Reply

Reply in the user's language (Hindi or English), short, with the key fact first, then the next action.

## Sources

https://epass.jharkhand.gov.in
https://www.publicservicesmap.in/states/jharkhand
