---
name: in-merchant-settlement
description: Help a shopkeeper reconcile QR settlements and raise a ticket for a missing payout (settlement nahi aaya, PhonePe Business, Paytm for Business)
homepage: https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
metadata:
  {
    "openclaw": { "emoji": "🏪", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "upi-payments",
        "access": "browser_login",
        "languages": ["hi"],
        "users": ["shopkeepers"],
        "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
        "checked": "2026-12-19",
      },
  }
---

# Merchant settlement not received

## When to use

- "settlement nahi aaya"
- "My QR payments from Tuesday have not been settled"
- "Kal ka settlement bank mein nahi aaya, kya karun?"

## What you need

Which merchant app (PhonePe Business, Paytm for Business or other), the date range, and the user logged in to that dashboard on this machine.
The bank statement lines for the payouts, if available.

## Steps

1. Open the merchant dashboard the user names in the OpenClaw browser. The user logs in; do not type passwords.
2. Open the settlements or payouts report for the date range. Read: date, amount, status, settlement reference.
3. Add up the day's collections from the transactions report and compare with the settlements. Say which days differ and by how much.
4. Check the bank statement lines the user sends for the settlement reference.
5. If a settlement is pending or failed, read the reason shown on the dashboard. If none, tell the user to use the app's help or support ticket option.
6. Draft the ticket text: dates, amounts, settlement reference, what is missing. Show it and wait for the user's yes before submitting.
7. On captcha, OTP, outage or a changed layout, stop and ask the user to do that step or to send a screenshot.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep full account, card, Aadhaar or PAN numbers, UPI IDs or phone numbers from what the user sends; show only the last four digits back.

## Reply

Reply in the user's language. First line: expected total vs settled total and the gap. Then the days affected and the ticket status.

## Sources

https://npci.org.in/what-we-do/upi/dispute-redressal-mechanism
