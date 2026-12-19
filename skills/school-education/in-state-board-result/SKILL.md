---
name: in-state-board-result
description: Find and read a state board SSC, HSC or intermediate result and explain pass, fail and grade (board result, roll number, UP, Bihar, MH, TN, KA)
homepage: https://upmsp.edu.in
metadata:
  {
    "openclaw": { "emoji": "🎓", "requires": { "config": ["browser.enabled"] } },
    "india":
      {
        "area": "school-education",
        "access": "browser_login",
        "languages": ["hi", "ta", "te", "kn", "mr", "bn", "gu"],
        "users": ["parents", "students"],
        "evidence": "https://news.careers360.com/cbse-class-12-result-2026-digilocker-umang-ivrs-cbse-gov-in-alternate-ways/amp",
        "checked": "2026-12-19",
      },
  }
---

# State board result lookup

## When to use

- "UP board 10th result dekho roll no 123456"
- "SSLC result enna"
- "Maharashtra HSC result check karo"

## What you need

The board and state, the class, the roll number and any other field the board asks, such as date of birth or registration number.

## Steps

1. Ask the board, class and roll number. Pick the board's own site: UP https://upmsp.edu.in, Bihar https://biharboardonline.com, Maharashtra https://mahresult.nic.in, Tamil Nadu https://dge.tn.gov.in, Karnataka https://karresults.nic.in. For other boards, ask the user for the official site.
2. Open the result page in the OpenClaw browser and enter the roll number and other fields as the page asks.
3. If the page shows a captcha, stop and ask the user to type it. Sites are slow on result day; if it is down or times out, say so and try again later or use the alternate routes the board lists. For CBSE, alternate routes include DigiLocker, UMANG and IVRS (Careers360).
4. Read: name, roll number, marks by subject, total, result (pass, fail, compartment) and grade or division.
5. Explain the result: what compartment or supplementary means, and where to go for verification or re-evaluation (see `in-verification-revaluation`).
6. Only look up the user's own or family result.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language. First line: pass or fail with total or percentage. Then marks by subject. End with the next action.

## Sources

https://upmsp.edu.in
https://biharboardonline.com
https://mahresult.nic.in
https://dge.tn.gov.in
https://karresults.nic.in
https://news.careers360.com/cbse-class-12-result-2026-digilocker-umang-ivrs-cbse-gov-in-alternate-ways/amp
