---
name: in-become-donor
description: Register the user as a blood donor on e-RaktKosh after approval and explain eligibility (blood donor, rakt daan, e-RaktKosh, donor registration).
homepage: https://eraktkosh.mohfw.gov.in
metadata:
  {
    "openclaw": { "emoji": "🩸", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["students", "youth"],
        "evidence": "https://eparlib.nic.in/bitstream/123456789/2977859/1/AU816_RQB8VY.pdf",
        "checked": "2026-12-19",
      },
  }
---

# Register as blood donor

## When to use

- "Blood donate karna hai, kaise register karun?"
- "Register me as a blood donor on e-RaktKosh"
- "Rakt daan ke liye naam likhwana hai"

## What you need

The user's full name, date of birth, gender, blood group if known, mobile number, city and state. Ask for any that are missing. The user must type any OTP or captcha.

## Steps

1. Open https://eraktkosh.mohfw.gov.in in the OpenClaw browser and find the donor registration link on the home page.
2. Fill the form fields the page shows (name, date of birth, gender, blood group, mobile, address) only with values the user gave. Leave unknown fields empty and ask.
3. If the portal asks for an OTP or captcha, stop and ask the user to enter it.
4. Before submitting, read back every value and wait for approval (see Approval).
5. After submission, tell the user what the portal shows as confirmation. If it shows nothing, say so and do not claim success.
6. For whether the user can donate, point to `in-donor-eligibility`.
7. If the page is down or does not load, say so, ask the user to try again later and do not guess. If the page layout has changed and a field named here is missing, tell the user and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not store the date of birth, mobile or address after the task. Show only the last four digits of the mobile.

## Reply

Reply in the user's language. First line: registered, or what is still needed. Then the next action.

## Sources

https://eraktkosh.mohfw.gov.in
https://eparlib.nic.in/bitstream/123456789/2977859/1/AU816_RQB8VY.pdf
