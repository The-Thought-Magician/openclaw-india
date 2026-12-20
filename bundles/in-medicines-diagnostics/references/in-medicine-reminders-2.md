---
name: in-medicine-reminders-2
description: Build a daily medicine timetable and send dose reminders with refill dates from a prescription (dawai reminder, tablet time, BP, sugar)
homepage: https://medicaldialogues.in/medicine/news/handwritten-prescriptions-pose-barrier-to-patient-understanding-indian-study-finds-150068
metadata:
  {
    "openclaw": { "emoji": "⏰" },
    "india":
      {
        "area": "medicines-diagnostics",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["chronic", "elders"],
        "evidence": "https://medicaldialogues.in/medicine/news/handwritten-prescriptions-pose-barrier-to-patient-understanding-indian-study-finds-150068",
        "checked": "2026-12-19",
      },
  }
---

# Medicine timetable and reminders

## When to use

- "Remind me to take BP tablet at 8am daily"
- "sugar ki goli ka reminder lagao"
- "Meri prescription se daily timetable bana do"

## What you need

A prescription photo or the medicine, dose, times and number of days. The chat app the user wants reminders on.

## Steps

1. Read each medicine, dose, timing (morning, night, before or after food) and duration from the prescription or message. Ask about anything unclear. Do not guess a dose.
2. Build a daily timetable in a table: time, medicine, dose, food instruction. Calculate the refill date from the number of tablets and the daily use, and say how you calculated it.
3. Show the timetable and ask for a yes before creating any reminder.
4. Once the user says yes, create reminders with the OpenClaw scheduler at the agreed times on the user's current chat app. Each reminder asks the user to reply 'taken' or 'skipped'.
5. If the user skips doses, say to tell the doctor. Do not change doses or advise doubling a missed dose. This is not medical advice. For any decision about taking, stopping or changing a medicine, send the user to their doctor or pharmacist.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.
Keep only medicine names, times and refill dates, and only with the user's yes. Do not keep the prescription photo, doctor or patient name.

## Reply

Answer in the user's language, short, with the key fact first, then the next action.
Use plain words and say what you could not confirm.

## Sources

https://medicaldialogues.in/medicine/news/handwritten-prescriptions-pose-barrier-to-patient-understanding-indian-study-finds-150068
