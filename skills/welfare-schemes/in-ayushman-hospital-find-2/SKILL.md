---
name: in-ayushman-hospital-find-2
description: Find nearby hospitals that accept Ayushman cards for a treatment (Ayushman hospital list, PM-JAY empanelled hospital, cashless).
homepage: https://hospital.pmjay.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🏨",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "welfare-schemes",
      "access": "browser_login",
      "languages": [
        "hi"
      ],
      "users": [
        "poor families"
      ],
      "evidence": "https://newsonair.gov.in/ab-pm-jay-achieves-historic-milestone-of-50-crore-ayushman-cards-reinforcing-indias-commitment-to-universal-health-coverage/",
      "checked": "2026-12-19"
    }
  }
---

# Find Ayushman empanelled hospitals

## When to use

- "Ayushman wala hospital kahan hai"
- "Which hospitals near Patna accept Ayushman card for heart surgery?"

## What you need

State, district, and the treatment or speciality needed.

## Steps

1. Ask for the state, district and the treatment.
2. Open https://hospital.pmjay.gov.in/ in the browser; it is a search form with no API.
3. Choose the state and district, then the speciality if the form offers it, and run the search.
4. If a captcha appears, ask the user to type it. Read the list: hospital name, address, speciality and contact shown.
5. Give the three or four nearest and say the list can change; tell the user to call the hospital before travelling and to carry the Ayushman card and an ID.
6. If the page is down or the search returns nothing, suggest retrying later or asking at the nearest government hospital's Ayushman help desk.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep OTPs, captcha text, login details or copies of documents after the task.

## Reply

Answer in the user's language, short.
First line: the key fact (status, eligibility, or what to do first).
Then the next action and the official link. Say plainly when the user must check the official page or visit an office.

## Sources

https://hospital.pmjay.gov.in/
https://pmjay.gov.in/
