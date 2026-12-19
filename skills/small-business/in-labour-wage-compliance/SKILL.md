---
name: in-labour-wage-compliance
description: Check state minimum wages, bonus and gratuity limits for your staff from official notices (minimum wage, bonus, gratuity, EPF, helper salary).
homepage: https://clc.gov.in/
metadata:
  {
    "openclaw": { "emoji": "👷" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["small employers"],
        "evidence": "https://www.epfo.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Minimum wage and bonus check

## When to use

- "Helper ko minimum wage kitni deni hai"
- "What is the minimum wage for a shop assistant in Karnataka?"
- "Staff ko Diwali bonus kitna dena padta hai?"

## What you need

The state, the kind of work or category (shop, skilled, unskilled), the pay period, and the pay the user gives now.
If the state or category is missing, ask. If the user sends a wage notification PDF or a salary slip, read it.

## Steps

1. Open the Citizen Corner, Minimum Wages section of https://clc.gov.in/ with web_fetch. The notices are PDFs for each state; there is no API.
2. Find the latest notification for the user's state, scheduled employment and category. Note its date and effective period, and the zone or area if the notice splits by area.
3. Compare the user's pay with the notified rate and say plainly whether it is at, above or below it. Show the notice name and date used.
4. For bonus and gratuity, explain only what the official page or the Act text says. Use https://www.epfo.gov.in/ for provident fund questions. If the user wants a number, ask for the wage, years of service and date, then show the working step by step.
5. If the site is down, the PDF is scanned or unreadable, or no notice is found, say so and give the link for the user to check. Do not guess a rate from memory.
6. Rates are revised often and differ by state. Tell the user to confirm with the state labour department or a professional before acting on a dispute.

## Privacy

Do not keep employee names, wages or ID numbers beyond the task.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
State the notified minimum wage with its notice date first, then whether the user's pay meets it, then the next check.

## Sources

https://clc.gov.in/
https://www.epfo.gov.in/
