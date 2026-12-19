---
name: in-fill-govt-form-help
description: Explain each field of a government form in your language and prepare answers from your speech or text; you submit (govt form, form kaise bharein).
homepage: https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
metadata:
  {
    "openclaw": { "emoji": "📋" },
    "india":
      {
        "area": "language-access",
        "access": "document",
        "languages": ["hi", "ta", "te", "bn", "mr", "kn", "gu", "ml", "pa"],
        "users": ["elders", "rural", "students"],
        "evidence": "https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai",
        "checked": "2026-12-19",
      },
  }
---

# Fill or translate a government form step by step

## When to use

- "Ye form kaise bharun?"
- "इस फॉर्म को मेरी भाषा में समझाओ"
- "Help me fill this scholarship form."

## What you need

The form as a PDF or photo. Ask which language the user wants, and which form it is if the title is unclear. Ask the user for each answer one field at a time.

## Steps

1. Read the form with OCR and list its sections and fields in order.
2. Go field by field. Translate the label, say in one sentence what to write, and ask the user for the answer by text or voice note. If a voice note comes in, transcribe it (Bhashini speech to text if keys are set up, see https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding).
3. Never invent an answer, a number or a date. If the user does not know, mark it "to fill" and say where to find it (for example, the ration card or the school mark sheet).
4. Note which fields need a document, a photo, a signature or a witness, and list the documents to attach.
5. When all fields are done, show the full list of answers for the user to check. You do not submit anything: the user signs and files at the office or on the official site.
6. If the form is online and asks for a captcha or OTP, the user types it themselves.
7. If a field is unclear, tell the user to ask the office that issued the form. Do not guess fees or deadlines.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Do not keep the document, its photo or any ID, phone or account numbers after answering. Show only the last four digits of any number back to the user. Delete the answers from memory when the user is done.

## Reply

Reply in the user's language. First line: the next field to answer. One field per message. At the end, give a checklist of documents.

## Sources

https://www.iamai.in/knowledge-centre/internet-in-india-2024-kantar-iamai
https://bhashini.gitbook.io/bhashini-apis/pre-requisites-and-onboarding
