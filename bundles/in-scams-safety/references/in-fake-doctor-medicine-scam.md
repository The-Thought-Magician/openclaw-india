---
name: in-fake-doctor-medicine-scam
description: Check a doctor's registration on the NMC Indian Medical Register and spot fake online pharmacy offers (online dawa, medicine scam, NMC)
homepage: https://www.nmc.org.in/information-desk/indian-medical-register
metadata:
  {
    "openclaw": {
      "emoji": "💊",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "scams-safety",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "everyone"
      ],
      "evidence": "https://www.nmc.org.in/information-desk/indian-medical-register",
      "checked": "2026-12-19"
    }
  }
---

# Fake online medicine or doctor consult

## When to use

- "Online dawa sasti mil rahi hai, is this pharmacy legit?"
- "Check if this doctor is registered with NMC"
- The user shares a website, WhatsApp ad or doctor's name offering a cure or discount.

## What you need

The doctor's full name, state and registration number if known, or the pharmacy site link and the offer.

## Steps

1. For a doctor, open https://www.nmc.org.in/information-desk/indian-medical-register in the OpenClaw browser.
2. Search by name, state medical council or registration number using the fields on that page. If a captcha appears, ask the user to type it or send it in chat.
3. Read the entry: name, registration number, council and year. If nothing matches, say that the doctor could not be found on the register and suggest checking the spelling and the state council.
4. For a pharmacy or offer, look for red flags: sells prescription medicine without a prescription, miracle cure claims, prices far below market, payment only by UPI to a personal account, no address or licence details.
5. Do not tell the user a medicine is safe or give dosage advice. For medical decisions tell them to speak to a registered doctor or a licensed pharmacist.
6. If the page is down or changed, say so and ask the user to retry later at the same link.
7. If money was lost, suggest `in-file-ncrp-complaint`.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep prescriptions or health details after the answer.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Reply in the user's language, short.
First line: registered or not found, or the main red flag. Then the next safe step.

## Sources

https://www.nmc.org.in/information-desk/indian-medical-register
