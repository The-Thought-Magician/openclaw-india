---
name: in-farm-expense
description: Record farm spending on seed, fertiliser, labour and diesel from voice or text and give a season total (kisan kharcha, khad, majdoori, expense book)
homepage: https://www.npci.org.in/
metadata:
  {
    "openclaw": {
      "emoji": "🌾"
    },
    "india": {
      "area": "upi-payments",
      "access": "document",
      "languages": [
        "hi",
        "mr",
        "pa"
      ],
      "users": [
        "farmers"
      ],
      "evidence": "https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01",
      "checked": "2026-12-19"
    }
  }
---

# Kisan expense book

## When to use

- "Khad pe 4000 kharcha"
- "Aaj majdoori 1500 di, likh lo"
- "Record 3000 rupees spent on seed today"

## What you need

A text or transcribed voice note with the item, amount, date (today if not said), the crop or field if known, and how it was paid (cash or UPI).

## Steps

1. Read the note: category (seed, fertiliser, pesticide, labour, diesel, irrigation, rent, other), amount, date, crop or plot, paid by.
2. Repeat it back in one line and ask for confirmation, since voice transcription can mishear amounts, for example 4000 versus 14000.
3. On a yes, add it to the user's expense list in their own OpenClaw workspace. Create the file only after the user agrees.
4. On request, give totals by category, by crop and for the season, and show the sums.
5. If the user also gives income from selling produce, keep it in a separate list and show profit or loss as a simple subtraction.
6. Do not give crop, subsidy or loan advice. For schemes, tell the user to ask the local agriculture office.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Keep only categories, amounts and dates. No Aadhaar, land record or bank numbers.

## Reply

Reply in the user's language, in Hindi, Marathi or Punjabi if they wrote it.
First line: what was recorded and the running total. Then ask if they want the season summary.

## Sources

https://www.npci.org.in/
https://www.businesstoday.in/latest/trends/photo/upi-in-november-about-9500-payments-every-second-and-a-record-824-million-a-day-570538-2026-12-01
