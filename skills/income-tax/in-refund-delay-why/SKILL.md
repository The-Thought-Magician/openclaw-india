---
name: in-refund-delay-why
description: Explain why an income tax refund is late from the status and intimation the user sends (refund nahi aaya, e-verify, 143(1), demand adjustment)
homepage: https://www.incometax.gov.in/
metadata:
  {
    "openclaw": { "emoji": "⏳" },
    "india":
      {
        "area": "income-tax",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["elders", "salaried", "students"],
        "evidence": "https://www.angelone.in/news/taxation/itr-processing-delays-continue-over-24-lakh-tax-returns-pending-beyond-90-days",
        "checked": "2026-12-19",
      },
  }
---

# Why is my refund late

## When to use

- "Refund 3 mahine se nahi aaya"
- "Why is my ITR refund delayed?"
- "Mera refund pending hai, kya karun?"

## What you need

The ITR acknowledgment, the refund status text, and the intimation under 143(1) if received (PDF, screenshot or text).
Ask for the assessment year and filing date if missing.

## Steps

1. Read what the user sent. Note the filing date, whether the return was e-verified, the processing status and any refund amount.
2. Check these likely causes one by one and say which fit: return not e-verified; return not yet processed; mismatch between return and AIS/26AS or Form 16; an outstanding demand adjusted against the refund; bank account not validated or not nominated; a refund attempt that failed.
3. For each cause that fits, give the fix and the matching skill: `in-refund-status`, `in-refund-bank-fix`, `in-refund-failed`, `in-rectification-154`.
4. If nothing fits, say the return may simply still be in processing, and ask the user to check the status on the portal or contact the department through the official page.
5. If the user sends nothing but a question, ask for the status text first. Do not guess processing times; link the official page.

## Privacy

Do not keep the documents beyond this chat.
Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

First line: the most likely cause. Then the other possible causes, then one next action.

## Sources

https://www.incometax.gov.in/
https://www.angelone.in/news/taxation/itr-processing-delays-continue-over-24-lakh-tax-returns-pending-beyond-90-days
