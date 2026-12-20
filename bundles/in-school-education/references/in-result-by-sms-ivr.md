---
name: in-result-by-sms-ivr
description: Give the SMS or IVR way to get a board result when the website is down or the phone has no internet (result SMS, IVR, feature phone).
homepage: https://www.cbse.gov.in
metadata:
  {
    "openclaw": { "emoji": "📱" },
    "india":
      {
        "area": "school-education",
        "access": "document",
        "languages": ["hi", "en", "bn", "or"],
        "users": ["parents", "rural", "students"],
        "evidence": "https://news.careers360.com/cbse-class-12-result-2026-digilocker-umang-ivrs-cbse-gov-in-alternate-ways/amp",
        "checked": "2026-12-19",
      },
  }
---

# Result via SMS/IVR fallback

## When to use

- "Net nahi chal raha, result SMS se kaise?"
- "Result ka SMS number batao"

## What you need

The board, class and year, and the roll number if the user wants the message text ready. You only give the format; you cannot send the SMS or make the call.

## Steps

1. Ask the board and class. For CBSE, open https://www.cbse.gov.in and look for the result SMS or IVR notice for that year.
2. News sites report that CBSE results can be had by SMS to 7738299899 in a format like CBSE12 <roll>. This is not confirmed on an official page; tell the user to verify the number and format on https://www.cbse.gov.in before use.
3. For other boards, ask the user to send the board's notice. Do not invent SMS numbers or IVR numbers.
4. Write the SMS text with the user's roll number so the user can copy it. Tell the user the operator's usual SMS charge may apply.
5. If the user has a smartphone with poor signal, mention DigiLocker or UMANG as other routes named in the linked news article, and say to check the board's notice.
6. You cannot send the SMS; the user must.

## Privacy

Do not keep the roll number after the task. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Put the key fact first, then the next action for the user.
Say clearly what you could not confirm and which official page to check.

## Sources

https://www.cbse.gov.in
https://news.careers360.com/cbse-class-12-result-2026-digilocker-umang-ivrs-cbse-gov-in-alternate-ways/amp
