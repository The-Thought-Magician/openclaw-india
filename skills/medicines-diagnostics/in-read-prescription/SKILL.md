---
name: in-read-prescription
description: Read a prescription photo and list each medicine, dose, timing and duration in plain words (prescription padhna, dawai kaise lein, handwriting)
homepage: https://janaushadhi.gov.in/ProductList.aspx
metadata:
  {
    "openclaw": { "emoji": "📝" },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "document",
        "languages": ["hi", "en", "ta", "bn", "mr"],
        "users": ["elders", "parents", "low-literacy"],
        "evidence": "https://medicaldialogues.in/medicine/news/handwritten-prescriptions-pose-barrier-to-patient-understanding-indian-study-finds-150068",
        "checked": "2026-12-19",
      },
  }
---

# Read my prescription

## When to use

- "Is prescription ka matlab batao"
- "ये दवाइयां कब और कैसे लेनी हैं?"
- "Doctor ki handwriting samajh nahi aa rahi"

## What you need

A clear photo or PDF of the prescription. Ask for a better photo if text is cut off or blurred.

## Steps

1. Read the prescription: doctor, date, each medicine, strength, dose, how many times a day, before or after food, and number of days.
2. List each medicine in a table: name, what it is (salt if printed), how much, when, for how long. Mark any item with unclear handwriting as 'unclear' and ask the user or the pharmacist to confirm. Never guess.
3. Cross-check medicine names against the Jan Aushadhi product list at https://janaushadhi.gov.in/ProductList.aspx when the user asks about generics. The page has no API; ask the user to send the row.
4. Offer the in-medicine-reminders-2 skill for a timetable.
5. This is not a diagnosis. Do not change doses. This is not medical advice. For any decision about taking, stopping or changing a medicine, send the user to their doctor or pharmacist.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Do not keep the prescription photo, doctor or patient name after answering.

## Reply

Answer in the user's language, short, with the key fact first, then the next action.
Use plain words and say what you could not confirm.

## Sources

https://janaushadhi.gov.in/ProductList.aspx
https://medicaldialogues.in/medicine/news/handwritten-prescriptions-pose-barrier-to-patient-understanding-indian-study-finds-150068
