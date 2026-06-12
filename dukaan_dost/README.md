# Dukaan Dost

Dukaan Dost is a Gradio demo app for small Pakistani shopkeepers. It helps a shopkeeper write customer WhatsApp replies, create supplier order messages, calculate profit, generate simple invoices, and more.

## Problem Solved
Small shopkeepers waste time on repetitive communication and calculations:
- customer WhatsApp replies
- supplier order coordination messages
- profit & margin calculations
- invoice/billing formatting
- basic business insights and inventory scanning

## Features
- **WhatsApp Reply Generator**: customer message → ready reply (tone + Roman Urdu/Urdu/English)
- **Supplier Message Generator**: supplier request → coordinated message (Roman Urdu/Urdu/English)
- **Profit Calculator**: cost vs selling price → profit + margin %
- **Invoice Maker**: customer name + items text → invoice + total
- **Shop Doctor**: estimate business health from revenue/profit + problem text
- **Inventory Scanner (Vision)**: shelf photo → inventory/reorder suggestions
- **Voice Assistant**: record voice → transcript + shopkeeper reply
- **Udhaar (Credit) Tracker**: simple in-session ledger
- **Product Ad Generator (Vision)**: product photo → short ad post
- **Dashboard**: KPIs + profit margin chart aggregated from actions

## Technologies Used
- Python
- Gradio (UI)
- FastAPI (server wrapper)
- Groq API (LLM + Whisper + Vision when `GROQ_API_KEY` is configured)
- Matplotlib (dashboard chart)
- python-dotenv

## Demo Flow (2–3 minutes)
1. WhatsApp Reply: `Delivery kab hogi?`, Friendly, Roman Urdu
2. Supplier Message: `Need 10 cartons milk urgently`, Roman Urdu
3. Profit Calculator: Cost `120`, Selling `150`
4. Invoice Maker: `Ali`, `2 bread 120, 1 milk 220, 3 eggs 30`
5. (Optional) Inventory Scanner + Voice Assistant + Dashboard refresh

## Run (local)
Use base Anaconda Python on this machine, not the project `.venv`.

```powershell
cd C:\Users\LOQ\Documents\Codex\2026-06-04\you-are-helping-build-dukaan-dost\dukaan_dost
python app.py
```

## Groq API Key
Put your Groq key in `.env`:

```text
GROQ_API_KEY=your_real_key_here
```

If the API is unavailable, the WhatsApp and Supplier tabs still return useful offline demo replies. Profit Calculator and Invoice Maker do not use AI.

## Hackathon Assets
- **Demo video script**: `dukaan_dost/demo_script.md`
- **Screenshot checklist**: `dukaan_dost/screenshot_checklist.md`
- Suggested repo readme for judges: `dukaan_dost/README_HACKATHON.md`


