---
name: in-mgnrega-demand-work
description: Draft a work demand application (Form 6) for MGNREGA and track it (MGNREGA, NREGA, kaam chahiye, job card, work demand, rozgar guarantee).
homepage: https://nrega.nic.in/
metadata:
  {
    "openclaw": {
      "emoji": "⛏️",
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
        "rural workers"
      ],
      "evidence": "https://pgportal.gov.in/",
      "checked": "2026-12-19"
    }
  }
---

# Apply for MGNREGA work

## When to use

- "Kaam chahiye gaon me"
- "MGNREGA me kaam kaise maangein"
- "Write a work demand letter for my job card"

## What you need

Job card number, village and gram panchayat, names of the household members who want work, dates available.

## Steps

1. Ask for the job card number, gram panchayat and who wants work and from when.
2. Draft the work demand application (Form 6 format) with the applicant's name, job card number, village and the dates; show it to the user.
3. Tell the user to submit it to the gram panchayat or programme officer and get a dated receipt; say that is the proof of demand.
4. Point to https://nrega.nic.in/ and the UMANG app for state-wise reports and details; read what the page offers.
5. If no work is given after the demand, tell the user to raise it with the programme officer, call the grievance helpline 1800-345-22-44 given in the batch source (check the page), or use `in-cpgrams-grievance`.
6. If the user has no job card, tell them to ask the gram panchayat for one; see `in-mgnrega-job-card-2`.
7. The agent only drafts; it does not submit the demand.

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

https://nrega.nic.in/
https://pgportal.gov.in/
