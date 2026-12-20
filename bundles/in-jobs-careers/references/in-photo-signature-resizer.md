---
name: in-photo-signature-resizer
description: Resize a photo and signature to an exam form's exact KB and pixel limits (photo size, signature size, SSC, passport photo, KB).
metadata:
  {
    "openclaw": { "emoji": "🖼️" },
    "india":
      {
        "area": "jobs-careers",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["rural-youth", "students", "women"],
        "evidence": "https://www.adda247.com/exams/ssc/ssc-received-28-lakh-applications-for-cgl-posts-against-14582-vacancies/",
        "checked": "2026-12-19",
      },
  }
---

# Resize photo and signature for an exam form

## When to use

- "photo 20-50 KB me kar do SSC ke liye"
- "signature resize karni hai"
- The user sends a photo and the size rules from the exam notification.

## What you need

The photo or signature image, and the limits from the exam notification: file size range in KB, width and height in pixels, format (JPG or PNG), and background colour. If the user does not know the limits, ask them to send the notification page or screenshot of the photo rules.

## Steps

1. Read the limits from the notification or the user's message. Write them back to the user in one line and confirm.
2. Check the image: face clearly visible for a photo, dark ink on white paper for a signature. Tell the user to retake it if it is blurred, cropped or dark.
3. Resize and compress the image with a local image tool. Pass the file path and the numbers as fixed arguments; never build a shell command from the user's text.
4. Check the result against every limit: KB size, pixel width and height, format. If the size is still too high, lower the quality step by step; if it is too low, raise quality. Do not stretch the face.
5. Send the file back with its final size and pixels. Tell the user that the form portal gives the final accept or reject.

## Privacy

Do not keep the user's photo or signature after sending the result. Delete the working copies.

## Reply

Say if the file now fits: final KB and pixels first, then the file. Ask whether they need the signature too.

## Sources

https://www.adda247.com/exams/ssc/ssc-received-28-lakh-applications-for-cgl-posts-against-14582-vacancies/
