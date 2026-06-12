# Dukaan Dost

## Problem
Small Pakistani shopkeepers waste time writing customer messages, following up with suppliers, calculating profit manually, and preparing basic invoices.

Dukaan Dost reduces this workload by turning these common tasks into a single, local-first assistant UI.

## Features (Hackathon Highlights)
- **WhatsApp Reply Generator**: Customer messages → quick replies (Roman Urdu / Urdu / English) with selectable tone (Friendly/Formal/Casual).
- **Supplier Message Generator**: Supplier requests → clear order/coordination messages (Roman Urdu / Urdu / English).
- **Profit Calculator**: Cost vs Selling price → instant profit and margin %.
- **Invoice Maker**: Customer name + “qty item price” list → formatted invoice + total.
- **Shop Doctor (Business Health)**: Estimate business health from monthly revenue/profit + free-text problem.
- **Inventory Scanner (Vision)**: Upload a shelf photo → inventory detection and reorder suggestions.
- **Voice Assistant**: Record audio → transcript + shopkeeper reply (Roman Urdu / Urdu / English).
- **Udhaar Tracker**: Simple credit ledger inside the app session.
- **Product Ad Generator (Vision)**: Upload product photo → short ad post copy (Roman Urdu / Urdu / English).
- **Dashboard**: Shows aggregated metrics based on actions taken (profit margin chart + KPI cards).

## Technologies Used
- **Python**
- **Gradio** (UI)
- **FastAPI** (API server wrapper)
- **Groq API** (LLM + Whisper + Vision models when `GROQ_API_KEY` is set)
- **Matplotlib** (dashboard chart)
- **python-dotenv** (env management)
- **uvicorn[standard]**

## Setup Instructions
1. Install dependencies:
   ```powershell
   cd d:\PROFESSIONAL ME\2. PROJECT\2. DUKAN DOST\dukaan_dost
   pip install -r requirements.txt
   ```
2. (Optional but recommended) Add your Groq key:
   - Create/update `.env` in this folder:
     ```text
     GROQ_API_KEY=your_real_key_here
     ```
3. Run the app:
   ```powershell
   python app.py
   ```

## Demo / Video
- Record a **2–5 minute** screen capture following the provided demo script:
  - `dukaan_dost/demo_script.md`
- Mention whether Groq API key is configured (if not, WhatsApp/Supplier still work; Profit/Invoice are deterministic).

## Screenshots
Use the checklist in:
- `dukaan_dost/screenshot_checklist.md`

Include at least:
- WhatsApp Reply
- Supplier Message
- Profit Calculator
- Invoice Maker
- Dashboard (after refresh)

## Repo Files (Quick Map)
- `app.py`: Gradio UI (all tabs)
- `server.py`: FastAPI routes + mounts Gradio at `/app`
- `ai_functions.py`: AI prompt wrappers
- `calculator.py`: Profit calculation
- `invoice.py`: Invoice parsing + formatting
- `inventory.py`: Vision inventory analysis
- `voice.py`: Speech-to-text + reply generation
- `dashboard.py`: KPI cards + profit margin chart

