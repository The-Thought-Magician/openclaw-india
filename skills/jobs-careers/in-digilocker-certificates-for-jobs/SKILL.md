---
name: in-digilocker-certificates-for-jobs
description: Fetch marksheets, caste and Aadhaar documents from DigiLocker for job forms (DigiLocker, marksheet, certificate, issued documents, jobs).
homepage: https://www.digilocker.gov.in/
metadata:
  {
    "openclaw": {
      "emoji": "🗂️",
      "requires": {
        "config": [
          "browser.enabled"
        ]
      }
    },
    "india": {
      "area": "jobs-careers",
      "access": "browser_login",
      "languages": [
        "hi",
        "en"
      ],
      "users": [
        "students"
      ],
      "evidence": "https://www.adda247.com/exams/ssc/ssc-received-28-lakh-applications-for-cgl-posts-against-14582-vacancies/",
      "checked": "2026-12-19"
    }
  }
---

# Collect certificates from DigiLocker

## When to use

- "marksheet digilocker se nikalo"
- "DigiLocker se caste certificate download kaise kare"
- "Put my 10th and 12th marksheets in one folder"

## What you need

Which documents the user needs (for example 10th, 12th, degree marksheet, caste certificate). The user must have a DigiLocker account and its login.

## Steps

1. Open https://www.digilocker.gov.in/ in the browser. DigiLocker has no open API for individuals through this skill, so work through the user's own account.
2. The user signs in themselves with their mobile number, OTP or PIN, or Aadhaar. If a captcha or OTP appears, stop and ask the user to type it; never guess or bypass it.
3. Go to Issued Documents (or the Pull Documents option) and search by issuer and document type, for example the board for a marksheet. Pick the documents the user named.
4. If the issuer is not listed, say the document is not available there and the user must get it from the issuer or the state portal.
5. Download the PDFs the user picked. Name them clearly (for example 10th-marksheet.pdf) in the user's folder.
6. Check the job notification for size and format limits (PDF or JPG, KB). Tell the user if a file must be resized; do not change the file without asking.
7. If the page is down, slow or looks different from these steps, tell the user, give the linked official page, and ask them to try later or follow what the page now shows.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Privacy

Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back. Do not keep the PIN or OTP. Do not copy the downloaded documents anywhere other than where the user asked. Show only the last four digits of any Aadhaar number.

## Reply

Reply in the user's language, short. First line: which documents were found and downloaded. Then any missing ones and where to get them.

## Sources

https://www.digilocker.gov.in/
https://www.adda247.com/exams/ssc/ssc-received-28-lakh-applications-for-cgl-posts-against-14582-vacancies/
