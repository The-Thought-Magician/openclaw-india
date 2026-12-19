---
name: in-bbps-electricity
description: Explain an electricity, gas or water bill, its due date and late fee, and pay it through BBPS in the user's UPI app (bijli bill, BBPS, discom, due date)
homepage: https://www.bharat-connect.com
metadata:
  {
    "openclaw": {
      "emoji": "💡",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "upi-payments",
      "access": "browser_login",
      "languages": [
        "hi"
      ],
      "users": [
        "everyone"
      ],
      "evidence": "https://www.npci.org.in/what-we-do/bbps/product-overview",
      "checked": "2026-12-19"
    }
  }
---

# Explain a utility bill and pay through BBPS

## When to use

- "Bijli bill kitna aaya hai?"
- "Is bill ki last date kya hai aur late fee kitni lagegi?"
- "Explain this electricity bill and help me pay it"

## What you need

A photo or PDF of the bill, or the user's login to their own bank or UPI web portal.
There is no public bill-fetch API; Bharat Connect is for billers and operating units only, so do not try to fetch a bill from a consumer number alone.

## Steps

1. If the user sent the bill, read: biller or discom, consumer number, billing period, units used, amount due, due date and any late-fee or surcharge line. Read the late fee from the bill itself; do not assume a rate.
2. Explain each charge in plain words: energy charge, fixed charge, tax or duty, arrears. Flag a big jump from the previous bill if the bill shows it.
3. To pay, tell the user to open the Bharat BillPay or BBPS section of their own UPI or bank app, pick the biller and enter the consumer number. If the user wants the agent to do it on a web portal, ask them to log in themselves in the OpenClaw browser and name the portal.
4. On the bill page, check that the biller, consumer number and amount match the bill. Stop there and show the user what will be paid.
5. The user enters their own UPI PIN or card details. If an OTP or captcha appears, ask the user to complete it.
6. If the page is down, has changed or does not list the biller, say so and point to the discom's official website, or to the NPCI BBPS page.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the consumer number or any login detail after the task.

## Reply

Reply in the user's language, short.
First line: amount due and due date. Then the late-fee note from the bill and how to pay.

## Sources

https://www.npci.org.in/what-we-do/bbps/product-overview
https://www.bharat-connect.com
