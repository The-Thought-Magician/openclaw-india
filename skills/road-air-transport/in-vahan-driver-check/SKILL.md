---
name: in-vahan-driver-check
description: Check a cab or bus number plate's registration and insurance before you travel (Vahan, gaadi number check, RC status, cab safety, mParivahan).
homepage: https://vahan.parivahan.gov.in
metadata:
  {
    "openclaw": { "emoji": "🚖", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "road-air-transport",
        "access": "browser_login",
        "languages": ["hi", "en"],
        "users": ["families", "women"],
        "evidence": "https://parivahan.gov.in/",
        "checked": "2026-12-19",
      },
  }
---

# Verify a vehicle's registration

## When to use

- "Is cab ki gaadi number check karo"
- "Check if this taxi's registration and insurance are valid"
- "Bus ka number plate sahi hai ya nahi dekhna hai"

## What you need

The number plate, for example from the cab app or a photo of the plate.
The user's own login on the Vahan portal, in the browser on their machine.
If the plate is missing, ask for it. Do not guess unclear letters; ask the user to confirm them.

## Steps

1. Open https://vahan.parivahan.gov.in in the OpenClaw browser and find the vehicle search or registration status option.
   The portal has no open API and shows a captcha.
2. The user logs in themselves. Do not ask for the password in chat.
3. Enter the plate number in the vehicle number field.
   Ask the user to type the captcha, or send it in chat for this one use.
4. Read the result: registration status, vehicle class, fuel type, registration validity, insurance validity.
   Compare vehicle class with the trip: a private car should not run as a paid cab unless the record shows a transport class.
5. If the page is down, shows an error or has changed, say so.
   Point the user to https://parivahan.gov.in/ and the mParivahan app, and say the app's current features must be checked there.
6. If the details do not match the vehicle, the driver or the cab app, tell the user to avoid the ride and report it to the cab app or the local police.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the owner's name, address, phone or chassis number from the result.
Keep only the plate and the checked date if the user asks for it.
Show other ID numbers only as their last four digits.

## Reply

Reply in the user's language.
First line: the plate, whether registration and insurance are valid, and the expiry dates.
Then any mismatch.
End with the next action, for example "Match the plate with the cab app before you sit."

## Sources

https://parivahan.gov.in/
https://vahan.parivahan.gov.in
