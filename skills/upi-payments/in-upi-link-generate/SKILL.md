---
name: in-upi-link-generate
description: Build a upi://pay link or QR text from a UPI ID and amount the user gives (UPI link, QR code, payment request, VPA).
homepage: https://www.npci.org.in/what-we-do/upi/specifications
metadata:
  {
    "openclaw": { "emoji": "🔗" },
    "india":
      {
        "area": "upi-payments",
        "access": "document",
        "languages": ["hi"],
        "users": ["freelancers", "sellers"],
        "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
        "checked": "2026-12-19",
      },
  }
---

# Create a UPI payment link/QR

## When to use

- "500 ka QR banao"
- "Make a UPI link for 1200 rupees for rent@okaxis"
- "mere UPI ID ka payment link banao"

## What you need

The payee's UPI ID, the payee's name, and optionally an amount and a short note. Ask for the UPI ID and name if missing. Check that the UPI ID looks like name@bank.

## Steps

1. Build the string locally with the pattern upi://pay?pa=<UPI ID>&pn=<name>&am=<amount>&cu=INR&tn=<note>. Leave out am and tn if the user gave none.
2. URL-encode the name and note (spaces become %20). Write the amount in plain digits with up to two decimals, no commas or rupee sign.
3. Show the full link and repeat the UPI ID, name and amount in words so the user can check them. A wrong UPI ID sends money to the wrong person.
4. For a QR, give the link text and tell the user to paste it into any QR generator they trust, or the QR section of their UPI app. Do not send the link to a website for the user.
5. Tell the user that apps differ in how they read these links, and the NPCI linking specification is the reference: https://www.npci.org.in/what-we-do/upi/specifications. If the page does not open, say to check it later.
6. Tell the user to test the link with a small amount before sharing it with customers.

## Privacy

Do not keep UPI IDs after the reply unless the user asks you to save them.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Never ask for or keep a UPI PIN, card PIN, CVV or OTP.

## Reply

Reply in the user's language, short. Put the key fact first, then the next action.

## Sources

https://www.npci.org.in/what-we-do/upi/specifications
