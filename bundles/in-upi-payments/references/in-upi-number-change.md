---
name: in-upi-number-change
description: Fix UPI after a changed phone number or SIM: re-register, remove the old number, link the account again (UPI number badla, SIM change).
metadata:
  {
    "openclaw": { "emoji": "📱" },
    "india":
      {
        "area": "upi-payments",
        "access": "document",
        "languages": ["hi"],
        "users": ["everyone"],
        "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
        "checked": "2026-12-19",
      },
  }
---

# Changed phone number: fix UPI

## When to use

- "number badla, UPI nahi chal raha"
- "I changed my SIM, how do I use UPI again?"
- "purana number band ho gaya, bank me naya number kaise jode"

## What you need

Whether the bank account still has the old number, whether the old number still works, the UPI app and the bank. Ask for what is missing.

## Steps

1. Ask the three questions above. The answer decides the path.
2. If the bank still has the old number: the user must first update the mobile number with the bank through its app, branch or ATM, as the bank allows. UPI links the account through the number the bank holds, so a new SIM alone will not work.
3. If the bank already has the new number: install the UPI app again or open it, verify the SIM when the app sends the verification SMS, choose the bank, and link the account. A new UPI PIN may be needed; use in-upi-pin-reset.
4. If the old number is gone and the UPI app is on a new phone, tell the user to remove the old device registration in the app if they can, or ask the bank to deregister UPI for the old number.
5. If the verification SMS does not arrive, check that the SIM is active, the SIM slot is the one the app uses, and SMS permission is on. If it still fails, tell the user to contact the bank.
6. Warn the user not to share OTPs with anyone offering to fix the number.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Never ask for or keep a UPI PIN, card PIN, CVV or OTP.

## Reply

Reply in the user's language, short. Put the key fact first, then the next action.

## Sources

https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01
