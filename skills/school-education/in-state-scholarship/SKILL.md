---
name: in-state-scholarship
description: Check a state scholarship application status on MahaDBT or Vidya Lakshmi and explain pending steps (scholarship status, MahaDBT, post matric)
homepage: https://mahadbtmahait.gov.in
metadata:
  {
    "openclaw": { "emoji": "🏅", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "school-education",
        "access": "browser_login",
        "languages": ["mr", "hi", "ta"],
        "users": ["parents", "students"],
        "evidence": "https://news.careers360.com/bihar-post-matric-nmms-sholarship-late-medhasoft-online-application-portal-verification-students-school-documents-required/amp",
        "checked": "2026-12-19",
      },
  }
---

# State scholarship tracker

## When to use

- "Mahadbt scholarship status"
- "Bihar post matric scholarship ka paisa kab aayega"
- "Vidya Lakshmi education loan application dekho"

## What you need

The student's login on the portal and the application ID.
The scheme name and the academic year.

## Steps

1. Ask which portal: MahaDBT at https://mahadbtmahait.gov.in or Vidya Lakshmi at https://www.vidyalakshmi.co.in. The Vidya Lakshmi site did not respond when last checked; if it is down, say so and retry later. For Bihar Post Matric and other state schemes, ask for the state's official scholarship portal.
2. Open the portal in the OpenClaw browser and let the user log in themselves. Do not ask for or store the password.
3. If there is a captcha or OTP, ask the user to type it.
4. Open the application status page. Read: scheme, application ID, status (submitted, under verification, approved, rejected, paid), the pending stage and any remark.
5. If pending at the school or college, say the student must contact that office; Bihar Post Matric delays have been linked to verification at institutes (Careers360). If a document is asked for, list it. If rejected, read the reason.
6. Do not edit the application or upload documents without the user's yes.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language. First line: status and the stage where it is. Then the pending action. End with the next action.

## Sources

https://mahadbtmahait.gov.in
https://www.vidyalakshmi.co.in
https://news.careers360.com/bihar-post-matric-nmms-sholarship-late-medhasoft-online-application-portal-verification-students-school-documents-required/amp
