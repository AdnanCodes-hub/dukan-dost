# Dukaan Dost — 2–5 Minute Hackathon Demo Script

## Goal (what judges should feel by the end)
Dukaan Dost helps a Pakistani shopkeeper instantly:
- reply to customers on WhatsApp (Roman Urdu / Urdu / English)
- write supplier order messages
- calculate profit
- generate an invoice
- (optionally) scan inventory from a shelf photo
- (optionally) talk to it by voice
- see an aggregated dashboard

> If Groq API key is not set, WhatsApp/Supplier still produce useful offline replies; Profit/Invoice remain deterministic.

---

## Setup (10 seconds)
1. Start the app: open terminal → run:
   - `python app.py`
2. Wait until the Gradio UI loads.
3. Point at the tabs and say: “Yeh ek single assistant hai jo shopkeeper ko daily kaam mein speed deta hai.”

---

## Part 1: WhatsApp Reply (35–45 seconds)
1. Go to tab: **WhatsApp Reply**
2. Enter:
   - Customer message: **Delivery kab hogi?**
   - Tone: **Friendly**
   - Language: **Roman Urdu**
3. Click **Reply Generate Karein**
4. Narrate: “Shopkeeper ko customer ke message ka ready reply mil jata hai—Roman Urdu mein, friendly tone mein.”
5. Read the generated reply aloud (or highlight it on screen).

---

## Part 2: Supplier Message (20–25 seconds)
1. Go to tab: **Supplier Message**
2. Enter:
   - Supplier request: **Need 10 cartons milk urgently**
   - Language: **Roman Urdu**
3. Click **Message Banao**
4. Narrate: “Ab shopkeeper apni supplier ko clear aur professional request message bhej sakta hai.”
5. Show the output text.

---

## Part 3: Profit Calculator (20 seconds)
1. Go to tab: **Profit Calculator**
2. Enter:
   - Cost Price: **120**
   - Selling Price: **150**
3. Click **Calculate**
4. Narrate: “Yeh instantly profit aur margin calculate karta hai.”
5. Mention: profit = 30, margin shown in %.

---

## Part 4: Invoice Maker (25–35 seconds)
1. Go to tab: **Invoice Maker**
2. Enter:
   - Customer name: **Ali**
   - Items:
     - **2 bread 120, 1 milk 220, 3 eggs 30**
3. Click **Invoice Banao**
4. Narrate: “Shopkeeper ko invoice format mein total cost aa jata hai—quick billing.”
5. Show invoice output.

---

## Part 5 (Optional but strong): Inventory Scanner (20–30 seconds)
1. Go to tab: **Inventory Scanner**
2. Upload a shelf photo (pre-selected for recording).
3. Click **Scan Inventory**
4. Narrate: “Photo se products detect karke low/critical stock ke liye suggestions milti hain.”
5. Show the generated inventory report.

---

## Part 6 (Optional): Voice Assistant (20–30 seconds)
1. Go to tab: **Voice Assistant**
2. Choose language: **Roman Urdu**
3. Press record and say a short query like:
   - “Milk ke order ka kya scene hai?”
4. Click **Jawab Do**
5. Narrate: “Bol ke poochho—transcript + reply aa jata hai.”

---

## Part 7: Dashboard (15–20 seconds)
1. Go to tab: **Dashboard**
2. Click **Refresh Dashboard**
3. Narrate:
   - “Yeh profit margin aur shop health ki aggregated insights dikhata hai.”
4. Show the chart and KPI cards.

---

## Closing (5–8 seconds)
“Dukaan Dost local shopkeepers ke liye day-to-day writing, billing aur business insights ko super fast banata hai.”

---

## Recording Notes
- Keep the demo moving; avoid reading prompts.
- Use the same example inputs every time for consistent judging.
- If Groq API is unavailable, still record Profit/Invoice flows (deterministic) and WhatsApp/Supplier offline outputs.

