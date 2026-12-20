---
name: in-medicines-diagnostics
description: India medicines and diagnostics: 65 step-by-step guides for medicine prices, generics, lab tests and prescriptions.
homepage: https://github.com/The-Thought-Magician/openclaw-india
metadata:
  {
    "openclaw": { "emoji": "💊" },
    "india":
      {
        "area": "medicines-diagnostics",
        "bundle": true,
        "count": 65,
      },
  }
---

# India medicines and diagnostics

## How to use

1. Find the task below that matches the user's request.
2. Read its file with `skills_read` using `relativePath`, for example `references/in-abha-fetch-report.md`.
   If `skills_read` cannot open companion files, read the file next to this SKILL.md with the file tool.
3. Follow that file exactly, including its Approval and Privacy sections.
   Never quote fees, charges or deadlines from memory, only from the official source the file names.

## Approval

Before pressing any button that submits, books, pays, files, cancels or sends, show the user exactly what will be submitted and wait for an explicit yes in chat. Never enter a payment PIN or UPI PIN. Ask the user to type any OTP or captcha themselves, or to send it in chat for this one use.

## Tasks

- Fetch reports from ABHA: Open the ABHA PHR with the user's consent and list linked lab reports and prescriptions (ABHA, PHR, health records, ABDM, lab report). File: `references/in-abha-fetch-report.md`
- Adult and elder vaccines: Explain which adult and elder boosters doctors usually discuss by age and health (flu, pneumococcal, shingles, hepatitis B, tetanus, bujurg tika). File: `references/in-adult-vaccines.md`
- Dog bite: what to do: Explain first aid and rabies vaccine steps after a dog, cat or monkey bite (kutte ka kaatna, ARV, rabies injection, anti-rabies). File: `references/in-animal-bite-rabies.md`
- Ayushman card and medicine costs: Check Ayushman Bharat PM-JAY eligibility and find empanelled hospitals through the official site (Ayushman card, PMJAY, golden card, Ayushman dawai). File: `references/in-ayushman-hospital-medicine.md`
- Register as blood donor: Register the user as a blood donor on e-RaktKosh after approval and explain eligibility (blood donor, rakt daan, e-RaktKosh, donor registration). File: `references/in-become-donor.md`
- Find blood donation camp: List upcoming blood donation camps from the e-RaktKosh camp page for the user's city (blood camp, rakt daan shivir, donation camp near me). File: `references/in-blood-camp.md`
- Blood price and replacement rules: Explain blood processing fees and replacement donor rules and read a blood bill the user sends (blood ka rate, processing fee, replacement donor). File: `references/in-blood-cost.md`
- Post an urgent blood request: Draft a shareable urgent blood request message with group, units, hospital and contact (urgent blood chahiye, blood request, e-RaktKosh). File: `references/in-blood-request.md`
- Book a home sample collection: Book a home blood sample collection on the lab's own site after approval (home collection, blood test at home, ghar par sample, lab booking). File: `references/in-book-lab-test.md`
- Is this medicine overpriced?: Check a medicine against its NPPA ceiling price and MRP on Pharma Sahi Daam (dawai ceiling price, overcharging, NPPA, MRP, price complaint). File: `references/in-ceiling-price-check.md`
- CGHS rate for a test or procedure: Look up the CGHS package rate for a test or procedure on the CGHS rate list (CGHS rate list, MRI rate, CGHS package, pensioner, empanelled lab). File: `references/in-cghs-rates.md`
- Is my batch flagged as substandard?: Check a medicine name and batch against CDSCO Not of Standard Quality and spurious drug alert lists (NSQ, batch number, ghatiya dawai, CDSCO alert). File: `references/in-check-nsq-batch.md`
- Child vaccination schedule: Build a child's UIP vaccine due-date chart from date of birth and set reminders (tika chart, baby vaccination, U-WIN, immunisation schedule). File: `references/in-child-vaccine-schedule.md`
- BP and sugar diary: Log BP and sugar readings the user sends and show the trend to share with a doctor (BP diary, sugar log, diabetes, hypertension). File: `references/in-chronic-disease-regime.md`
- Create or download my ABHA number: Guide the user to create an ABHA number or download the ABHA card on the official portal (ABHA card, health ID, ABDM, ABHA number). File: `references/in-create-abha.md`
- Can I donate?: Explain blood donor eligibility (age, weight, last donation, medicines, tattoo) and what to ask the blood bank (blood donate, rakt daan). File: `references/in-donor-eligibility.md`
- Child dose check: Explain how a child's syrup or paracetamol dose is read from a prescription or label and when to call the doctor (bachche ki dose, Calpol, syrup dose, weight). File: `references/in-dosage-check-child.md`
- Can I take these together?: Read prescriptions and strips and flag combinations to ask a doctor or pharmacist about (dawai ek saath, drug interaction, BP ki goli, OTC, food). File: `references/in-drug-interaction.md`
- Is my chemist licensed?: Explain how to check the drug licence of a pharmacy with the state drug controller (chemist licence, online pharmacy asli ya nakli). File: `references/in-drug-license-check.md`
- Identify this pill: Explain why a loose tablet cannot be safely identified from a photo and how to get it identified (goli kaunsi hai, pill identifier, unknown tablet). File: `references/in-elder-pill-photo.md`
- Explain my lab report: Read a lab report PDF or photo and explain each value in plain words, flagging out-of-range results (blood test, HbA1c, thyroid, report samjhao). File: `references/in-explain-lab-report-2.md`
- Family health folder: Keep and fetch reports and prescriptions per family member in local storage the user controls (papa ki report, family health records, prescription folder). File: `references/in-family-health-vault.md`
- Find a blood bank and check stock: Find blood banks near the user and check component stock on e-RaktKosh where updated (blood bank near me, A+ blood chahiye, rakt kosh, stock). File: `references/in-find-blood-bank.md`
- Nearest Jan Aushadhi Kendra: Find the nearest Jan Aushadhi Kendra by pincode or place on the official locator (Jan Aushadhi, generic medicine shop, sasti dawai). File: `references/in-find-jan-aushadhi-kendra.md`
- Nearest diagnostic lab: Find diagnostic labs near the user from OpenStreetMap and point to the NABL directory for accredited labs (blood test lab near me, NABL, pathology). File: `references/in-find-lab-near-me.md`
- Free diagnostics at govt facilities: Explain which tests are free at an Arogya Mandir or district hospital (free diagnostics, sarkari hospital free test, NHM, Arogya Mandir) File: `references/in-free-diagnostics.md`
- Free medicines at govt hospital: Check whether a medicine is on a state free-drug list or the NLEM for government hospitals (free dawai, EDL, sarkari aspatal, NLEM) File: `references/in-free-medicines-hospital.md`
- Cheaper generic and Jan Aushadhi price: Find the same-salt generic and Jan Aushadhi price for a brand medicine and show the saving (sasta generic, Jan Aushadhi, MRP, substitute) File: `references/in-generic-alternative.md`
- Find a health camp: Guide to find free health, eye and blood-pressure camps near you (free camp, health camp, netra shivir, swasthya shivir) File: `references/in-health-camp-finder.md`
- HPV vaccine for girls: Explain HPV vaccine availability for girls and the national HPV programme (HPV tika, cervical cancer vaccine, girls vaccination) File: `references/in-hpv-vaccine-2.md`
- Medicine reimbursement file: Organise pharmacy bills and prescriptions into a claim set for a health insurer or employer (medicine claim, reimbursement, bills) File: `references/in-insurance-medicine-claim.md`
- Is it in stock at Kendra?: Explain how to check if a Jan Aushadhi Kendra has a medicine and how to ask by product code (Jan Aushadhi stock, kendra, product code) File: `references/in-jan-aushadhi-stock.md`
- Test price comparison: Guide to judge a lab test price against government CGHS rates and quotes you send (CBC rate, lab test price, blood test cost, CGHS) File: `references/in-lab-test-price-compare.md`
- Report medicine unavailable: File a non-availability complaint for a scheduled medicine through NPPA Pharma Jan Samadhan (insulin not available, medicine shortage, NPPA) File: `references/in-medicine-availability-shortage.md`
- Find the salt of a brand: Find the generic salt and strength of a brand medicine (Dolo 650 mein kya hai, composition, salt name, Pharma Sahi Daam) File: `references/in-medicine-composition-lookup.md`
- Medicine timetable and reminders: Build a daily medicine timetable and send dose reminders with refill dates from a prescription (dawai reminder, tablet time, BP, sugar) File: `references/in-medicine-reminders-2.md`
- Audit my pharmacy bill: Check a pharmacy or hospital medicine bill photo for prices above ceiling or MRP, expired batches and wrong GST (bill check, overcharge, MRP, ceiling price) File: `references/in-mrp-vs-bill-audit.md`
- Essential medicine check: Check if a medicine is in the National List of Essential Medicines (NLEM 2022) and under price control (NLEM check, essential medicine, DPCO) File: `references/in-nlem-check.md`
- Spot a fake online pharmacy: Check a website or WhatsApp seller for fake online pharmacy signs before you order (fake medicine site, online dawai scam, safe pharmacy) File: `references/in-online-pharmacy-scam.md`
- Open a Jan Aushadhi store: Explain eligibility, documents, fees and online steps to open a Jan Aushadhi Kendra and draft your checklist (Jan Aushadhi franchise, D.Pharm, store) File: `references/in-open-jan-aushadhi-kendra.md`
- Order medicines for me: Prepare an online pharmacy cart from a prescription on the user's own account; the user pays (order dawai online, 1mg, PharmEasy, Apollo) File: `references/in-order-medicine-online.md`
- Complain about overcharged medicine: Draft and file an NPPA overcharging complaint when a chemist charged above MRP, using bill details (MRP se zyada, overcharging, Pharma Jan Samadhan) File: `references/in-overcharge-complaint.md`
- Chemist open now: Find a chemist that may be open now at night or on Sunday using OpenStreetMap data (raat ko medical store, 24 hour chemist, medical shop open) File: `references/in-pharmacy-nearby-open.md`
- Pregnancy scan and test explainer: Explain pregnancy scan terms, ANC lab values and the antenatal visit checklist from your report (pregnancy report, ultrasound, ANC, PMSMA) File: `references/in-pregnancy-reports.md`
- Is this medicine safe in pregnancy?: Look up published pregnancy and breastfeeding cautions for a medicine and tell you to ask your doctor (pregnancy safe dawai, LactMed, garbhavastha) File: `references/in-pregnancy-safe-meds.md`
- Mother vaccines and ANC schedule: List pregnancy vaccines, iron-calcium tablets and antenatal visit timing with PMMVY cash support (garbhavastha tika, Td, IFA, PMSMA, PMMVY) File: `references/in-pregnancy-tt.md`
- Compare medicine prices: Compare the price of the same salt across brands and generics from bills and NPPA lookups (sabse sasta brand, MRP compare, price per tablet) File: `references/in-price-compare.md`
- Pulse Polio days: Tell the user about Pulse Polio rounds and how to confirm the date and booth from official notices (Pulse Polio kab hai, polio drops, bachon ko boond) File: `references/in-pulse-polio.md`
- Rare blood group donors: Guide to reach the ICMR rare blood donor registry for Bombay (hh) and rare groups (Bombay blood group donor, rare blood, NIIH) File: `references/in-rare-blood.md`
- Read my prescription: Read a prescription photo and list each medicine, dose, timing and duration in plain words (prescription padhna, dawai kaise lein, handwriting) File: `references/in-read-prescription.md`
- Report a medicine side effect (ADR): Report a suspected side effect of a medicine to PvPI with medicine, batch and reaction details (ADR, side effect, dawai reaction, PvPI) File: `references/in-report-adverse-drug-reaction.md`
- Report a bad or fake medicine: Draft a complaint about a substandard or spurious medicine to the state drug controller or CDSCO (nakli dawai, drug complaint, CDSCO) File: `references/in-report-bad-medicine.md`
- Compare with old reports: Compare the same lab test across a user's old and new reports and show the trend over years (report compare, pichli report, sugar, HbA1c, TSH) File: `references/in-report-trend.md`
- Explain an MRI, CT or X-ray report: Explain MRI, CT scan and X-ray report wording in plain language from a PDF or photo (radiology report, impression, MRI report, CT scan report) File: `references/in-scan-report-explain.md`
- Prepare reports for a doctor visit: Build a one-page summary of history, medicines and latest reports for a doctor visit (doctor summary, prescription, medical history, report file) File: `references/in-share-report-doctor.md`
- Snake-bite first aid: Give snake-bite first-aid do and don't steps and tell the user to reach a hospital with anti-venom at once (saap ka katna, snakebite, anti-venom) File: `references/in-snake-bite.md`
- Is my medicine fake?: Guide a check of whether a medicine is fake: strip QR, batch, maker licence and CDSCO alerts (nakli dawai, spurious drug, drug alert) File: `references/in-spurious-medicine-check.md`
- TB treatment support: Explain TB treatment reminders, Nikshay Poshan Yojana support and common side effects, and when to call the health worker (TB dawai, Nikshay, DOTS) File: `references/in-tb-medicine.md`
- Test preparation and fasting: Tell how to prepare for a blood or scan test: fasting hours, water, medicines (sugar test, fasting, lab test preparation, khali pet) File: `references/in-test-preparation.md`
- Free blood for thalassemia: Explain free blood support for thalassemia and sickle cell patients and how to register (thalassemia, sickle cell, free blood, khoon) File: `references/in-thalassemia-blood.md`
- Track a medicine order: Read an online pharmacy order SMS or email and report delivery status and what to do if it is late (medicine order, delivery, e-pharmacy) File: `references/in-track-medicine-order.md`
- Cancer and NLEM drug price check: Check whether a cancer or NLEM drug price is within the 30 percent trade margin cap or ceiling price (NPPA, cancer medicine price, MRP) File: `references/in-trade-margin-cap.md`
- Vaccines for travel or Hajj: List vaccines usually required for a destination or Hajj (yellow fever, meningococcal, polio) and where to get them (travel vaccine, Hajj, port health) File: `references/in-travel-vaccines.md`
- U-WIN record and vaccination certificate: Check a child's vaccine doses given and due on U-WIN and get the vaccination certificate (U-WIN, tika, immunisation record, CoWIN certificate) File: `references/in-uwin-status.md`
- What is this tablet for?: Explain what a tablet or medicine is for, common uses, side effects and warnings from a strip photo or name (dawai, goli, Pantop D, side effect) File: `references/in-what-is-this-medicine.md`
