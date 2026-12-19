---
name: in-rte-apply
description: Fill the state RTE 25% quota school admission form on your login with documents ready, asking approval before submit (RTE form, 25 percent quota).
homepage: https://student.maharashtra.gov.in/adm_portal
metadata:
  {
    "openclaw": { "emoji": "👶", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "school-education",
        "access": "browser_login",
        "languages": ["hi", "mr", "gu", "ta"],
        "users": ["parents", "rural"],
        "evidence": "https://news.careers360.com/up-rte-admission-2026-27-private-schools-25-percent-quota-online-application-lottery-system-nursery-lkg-ukg-class1-eligibility",
        "checked": "2026-12-19",
      },
  }
---

# Fill RTE application

## When to use

- "RTE form bharna hai bachche ka"
- "RTE application help"
- "RTE form bharayche aahe, madat kara"

## What you need

The state, the child's date of birth and class applied for, parent income and caste documents, address proof, birth certificate, Aadhaar and photos. Rules and dates are in the state's admission notice; do not state them from memory.

## Steps

1. Open the OpenClaw browser on the user's machine. The user signs in themselves; never ask for or keep a password. Open the state's RTE portal. Known portals: https://rte.upsdc.gov.in (UP), https://student.maharashtra.gov.in/adm_portal (MH), https://rte.gujarat.gov.in (GJ), https://rteportal.mp.gov.in (MP), https://tnschools.gov.in (TN). Some did not respond from our checker network; confirm the URL in the current admission notice.
2. Read the notice to the user: eligibility, dates, documents. Use `in-rte-eligibility` and `in-rte-docs-checklist` if not done.
3. Register or sign in. The user enters any OTP and captcha. Fill the form from details the user gave: child, parents, address, income, category, and school choices in the user's order.
4. Upload documents in the size and format the page states.
5. If the page asks for a captcha or OTP, stop and ask the user to enter it. If the site is down or shows a maintenance notice, say so and suggest trying later. If the page layout differs from these steps, describe what you see and follow the on-screen labels.
6. Before the final submit, show every field and the schools chosen. After submit, tell the user to save the acknowledgement and the application number.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the child's birth certificate, Aadhaar or income numbers after the task. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Put the key fact first, then the next action for the user.
Say clearly what you could not confirm and which official page to check.

## Sources

https://rte.upsdc.gov.in
https://student.maharashtra.gov.in/adm_portal
https://rte.gujarat.gov.in
https://rteportal.mp.gov.in
https://tnschools.gov.in
https://news.careers360.com/up-rte-admission-2026-27-private-schools-25-percent-quota-online-application-lottery-system-nursery-lkg-ukg-class1-eligibility
