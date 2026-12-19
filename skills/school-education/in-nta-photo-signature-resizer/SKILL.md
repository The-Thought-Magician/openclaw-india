---
name: in-nta-photo-signature-resizer
description: Resize and compress a photo and signature to the NTA or state exam size and format (photo 10-200 KB, signature resize, passport photo).
homepage: https://nta.ac.in
metadata:
  {
    "openclaw": { "emoji": "🖼️" },
    "india":
      {
        "area": "school-education",
        "access": "document",
        "languages": ["hi", "en"],
        "users": ["jobseekers", "students"],
        "evidence": "https://news.careers360.com/neet-ug-2026-exam-concludes-top-mbbs-colleges-aiims-cutoff-650-score-expected-nta-cities-admission-ranks-22-79-lakh-aiims/amp",
        "checked": "2026-12-19",
      },
  }
---

# Photo and signature fixer for exam forms

## When to use

- "Photo 10-200 KB mein karo"
- "Resize my signature to the size in the NEET bulletin"

## What you need

The photo and signature image files, and the size spec (width, height, KB range, format) from the exam bulletin. If the user has not given the spec, ask for the bulletin page or read it from https://nta.ac.in.

## Steps

1. Take the spec from the current bulletin. Never assume it from memory. List the limits for photo and signature separately.
2. Check each file's current dimensions, size and format with a local image tool, without sending the file anywhere.
3. Crop only to the background and face area; do not edit the face or change the signature strokes.
4. Resize to the dimensions, then lower the JPEG quality until the file is inside the KB range. Check the result against every limit.
5. Save the new files with new names. Keep the originals unchanged.
6. If the file cannot reach the range without damage, tell the user and suggest a fresh photo.
7. Do not build shell commands from the user's text; use the file paths the user chose.

## Privacy

Process files only on the user's own machine. Delete working copies after the user has the final files. Never store full Aadhaar, PAN, bank account or card numbers in memory or files; show only the last four digits back.

## Reply

Answer in the user's language, short.
Put the key fact first, then the next action for the user.
Say clearly what you could not confirm and which official page to check.

## Sources

https://nta.ac.in
