---
name: in-msme-interest-calc
description: Compute compound interest on overdue MSME invoices (3x RBI bank rate, MSMED Act s.16) and draft a demand notice (late payment interest, MSME).
homepage: https://www.rbi.org.in/
metadata:
  {
    "openclaw": { "emoji": "🧮" },
    "india":
      {
        "area": "small-business",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["small suppliers"],
        "evidence": "https://samadhaan.msme.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Interest on late MSME payments

## When to use

- "Is invoice par kitna byaj banta hai late payment ka"
- "Calculate interest on my overdue invoice of Rs 2 lakh."
- The user sends invoices and asks for a demand letter.

## What you need

For each invoice: invoice date, date of acceptance or delivery, amount, any part payment and its date, and today's date. Ask the user for the Udyam registration status.
The RBI bank rate for each period from the RBI site.

## Steps

1. Work out the due date: the agreed date, but not later than 45 days from acceptance (MSMED Act 2006, s.15). If there is no agreement, 15 days applies from acceptance. Ask the user which applies and show your reading.
2. Get the RBI bank rate for each period from https://www.rbi.org.in/ with web_fetch, or ask the user for it. If you cannot confirm it, do not guess; leave the rate as a named input.
3. Apply s.16: compound interest with monthly rests at three times the bank rate notified by RBI. Compute month by month and show the table (period, rate, principal, interest).
4. Show the total interest and the total due. Round to the rupee and state any assumption.
5. Offer a demand notice: buyer name, invoice list, amount, interest and a payment deadline set by the user. Keep it factual. Say it is a draft and a lawyer can check it.
6. For filing, use `in-msme-delayed-payment`; the Samadhaan page https://samadhaan.msme.gov.in/ has the process.
7. This is arithmetic from the Act, not legal advice; point to the MSE Facilitation Council or a lawyer for disputes.

## Privacy

Do not keep invoice copies or buyer GST numbers.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Give the total due and total interest first, then the table, then the demand notice if asked.

## Sources

https://samadhaan.msme.gov.in/
https://www.rbi.org.in/
