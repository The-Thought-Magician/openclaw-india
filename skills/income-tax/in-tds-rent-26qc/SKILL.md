---
name: in-tds-rent-26qc
description: Explain TDS on rent above 50,000 rupees a month and prepare Form 26QC and Form 16C on the NSDL page for the tenant (26QC, kiraya TDS, rent TDS)
homepage: https://www.onlineservices.tin.nsdl.com/etaxnew/tdsnontds.jsp
metadata:
  {
    "openclaw": { "emoji": "🔑", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "income-tax",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["landlords", "salaried"],
        "evidence": "https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions",
        "checked": "2026-12-19",
      },
  }
---

# TDS on rent (Form 26QC)

## When to use

- "Rent pe TDS kab katna hai?"
- "Do I need to deduct TDS on rent of 60,000 a month?"
- "Form 26QC kaise bharein?"

## What you need

Tenant and landlord PANs, rent per month, the month of payment or the month the tenancy ended, the property address, and the tenant's net-banking access.
Ask for each missing item.

## Steps

1. Check applicability: this skill assumes rent above Rs 50,000 a month. Confirm this limit, the rate, who must deduct and when, on the official page; do not rely on memory.
2. Collect the details above. Confirm both PANs by last four digits only.
3. Open the NSDL page https://www.onlineservices.tin.nsdl.com/etaxnew/tdsnontds.jsp for Form 26QC. This link did not open from every network, so if it fails, go to https://www.incometax.gov.in/ and follow the TDS link, or tell the user to check the page.
4. Fill the fields from what the user confirmed. Show the full summary and wait for yes (see Approval). The user types any captcha or OTP themselves.
5. The user pays the challan on their own net banking. Never enter any PIN or password.
6. After payment, explain that the tenant downloads Form 16C from TRACES at https://traces.tdscpc.gov.in/ and gives it to the landlord.
7. If the portal is down or shows a maintenance message, say so, and ask the user to try again later. If a page looks different from these steps, describe what you see and point to the linked official page instead of guessing.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep PANs, the rent amount or the address beyond this chat.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: whether TDS applies and the amount, per the official page. Then the next action.

## Sources

https://www.onlineservices.tin.nsdl.com/etaxnew/tdsnontds.jsp
https://traces.tdscpc.gov.in/
https://www.freepressjournal.in/business/880-crore-itrs-filed-but-2464-lakh-still-pending-refund-wait-raises-big-questions
