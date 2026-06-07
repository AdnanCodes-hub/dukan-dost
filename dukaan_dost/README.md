# Dukaan Dost

Dukaan Dost is a Gradio demo app for small Pakistani shopkeepers. It helps a shopkeeper write customer WhatsApp replies, create supplier order messages, calculate profit, and generate simple invoices.

## Demo Flow

1. WhatsApp Reply: `Delivery kab hogi?`, Friendly, Roman Urdu
2. Supplier Message: `Need 10 cartons milk urgently`, Roman Urdu
3. Profit Calculator: Cost `120`, Selling `150`
4. Invoice Maker: `Ali`, `2 bread 120, 1 milk 220, 3 eggs 30`

## Run

Use base Anaconda Python on this machine, not the project `.venv`.

```powershell
cd C:\Users\LOQ\Documents\Codex\2026-06-04\you-are-helping-build-dukaan-dost\dukaan_dost
python app.py
```

## API Key

Put your Groq key in `.env`:

```text
GROQ_API_KEY=your_real_key_here
```

If the API is unavailable, the WhatsApp and Supplier tabs still return useful offline demo replies. Profit Calculator and Invoice Maker do not use AI.