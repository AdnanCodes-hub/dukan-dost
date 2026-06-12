# DEMO ORDER FOR JUDGES:
# 1. WhatsApp Reply  -> "Delivery kab hogi?" -> Friendly -> Roman Urdu
# 2. Supplier Msg    -> "Need 10 cartons milk urgently" -> Roman Urdu
# 3. Profit Calc     -> Cost: 120, Selling: 150
# 4. Invoice Maker   -> Ali, "2 bread 120, 1 milk 220, 3 eggs 30"
# Total demo time: ~90 seconds

import base64
import os
import re
import tempfile

import gradio as gr

from ai_functions import (
    analyze_shop_health,
    generate_supplier_message,
    generate_whatsapp_reply,
    language_directive,
)
from calculator import calculate_profit
from examples import (
    INVOICE_EXAMPLES,
    PROFIT_EXAMPLES,
    SUPPLIER_EXAMPLES,
    WHATSAPP_EXAMPLES,
)
from invoice import generate_invoice, parse_items
from dashboard import init_state, update_state, render_dashboard
from inventory import analyze_inventory, VISION_MODEL
from dotenv import load_dotenv

load_dotenv()


def _generate_product_ad(image_path: str, language: str) -> str:
    if image_path is None:
        return "Pehle ek product ki photo upload karein."
    try:
        api_key = os.getenv("GROQ_API_KEY", "").strip()
        from groq import Groq
        client = Groq(api_key=api_key)
        with open(image_path, "rb") as f:
            image_data = base64.b64encode(f.read()).decode("utf-8")
        ext = os.path.splitext(image_path)[1].lower().lstrip(".") or "jpg"
        mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
        prompt = f"""You are a marketing assistant for a Pakistani retail shopkeeper.
Look at this product image and write a short, catchy social media post to advertise it.

OUTPUT LANGUAGE (must follow strictly): {language_directive(language)}

Format:
- 2-3 exciting lines describing the product
- Price placeholder like "Sirf Rs. [price] mein!"
- A call to action like "WhatsApp karein" or "Aaj hi lein"
- 3-4 relevant emojis
Keep it under 5 lines. Make it sound like a local dukaan owner posting on Facebook/WhatsApp."""
        response = client.chat.completions.create(
            model=VISION_MODEL,
            messages=[{"role": "user", "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{image_data}"}},
            ]}],
            temperature=0.7, max_tokens=200,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print("PRODUCT AD ERROR:", e)
        return "Maafi chahta hoon, abhi service available nahi. Thori der baad try karein."


THEME = gr.themes.Base(
    primary_hue=gr.themes.colors.green,
    secondary_hue=gr.themes.colors.green,
    neutral_hue=gr.themes.colors.gray,
    radius_size=gr.themes.sizes.radius_md,
    font=gr.themes.GoogleFont("Inter"),
).set(
    # Buttons
    button_primary_background_fill="#006a3a",
    button_primary_background_fill_hover="#00522b",
    button_primary_text_color="#ffffff",
    button_primary_border_color="#006a3a",
    button_primary_border_color_hover="#006a3a",
    button_secondary_background_fill="#d9e6da",
    button_secondary_background_fill_hover="#c4d9c5",
    button_secondary_text_color="#00522b",
    button_secondary_border_color="#bdcabd",
    # Body / container
    body_background_fill="#f9f9fc",
    body_text_color="#1a1c1e",
    body_text_color_subdued="#1a1c1e",
    # Blocks
    block_background_fill="#ffffff",
    block_border_color="#bdcabd",
    block_border_width="1px",
    block_label_text_color="#1a1c1e",
    block_label_text_weight="600",
    block_title_text_color="#1a1c1e",
    block_title_text_weight="700",
    block_shadow="0 2px 8px rgba(0,0,0,0.05)",
    # Inputs
    input_background_fill="#f3f3f6",
    input_border_color="#bdcabd",
    input_border_color_focus="#006a3a",
    input_shadow_focus="0 0 0 2px rgba(0,106,58,0.15)",
    # Tabs / accent
    border_color_accent="#006a3a",
    color_accent="#006a3a",
    color_accent_soft="#d9e6da",
    # Links / highlights
    link_text_color="#006a3a",
    link_text_color_hover="#00522b",
    link_text_color_active="#006a3a",
    link_text_color_visited="#006a3a",
)

CUSTOM_CSS = """
/* Inter font */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

/* ── 1. KILL DARK MODE COMPLETELY ──────────────────────────────── */
/* Override every CSS variable Gradio uses, on every selector it might apply to */
*, *::before, *::after,
:root, html, body,
.dark, [data-theme="dark"],
.gradio-container, .gradio-container * {
    --body-background-fill:            #f9f9fc !important;
    --body-text-color:                 #1a1c1e !important;
    --body-text-color-subdued:         #1a1c1e !important;
    --background-fill-primary:         #ffffff !important;
    --background-fill-secondary:       #f3f3f6 !important;
    --block-background-fill:           #ffffff !important;
    --block-border-color:              #bdcabd !important;
    --block-label-text-color:          #1a1c1e !important;
    --block-title-text-color:          #1a1c1e !important;
    --input-background-fill:           #f3f3f6 !important;
    --input-background-fill-focus:     #ffffff !important;
    --input-border-color:              #bdcabd !important;
    --input-placeholder-color:         #6e7a6f !important;
    --color-accent:                    #006a3a !important;
    --color-accent-soft:               #d9e6da !important;
    --primary-500:                     #006a3a !important;
    --primary-600:                     #006a3a !important;
    --primary-50:                      #d9e6da !important;
    --button-primary-background-fill:       #006a3a !important;
    --button-primary-background-fill-hover: #00522b !important;
    --button-primary-text-color:            #ffffff !important;
    --button-primary-border-color:          #006a3a !important;
    --button-secondary-background-fill:       #d9e6da !important;
    --button-secondary-background-fill-hover: #c4d9c5 !important;
    --button-secondary-text-color:            #00522b !important;
    --checkbox-label-background-fill:          #f3f3f6 !important;
    --checkbox-label-background-fill-hover:    #e8e8ea !important;
    --checkbox-label-background-fill-selected: #006a3a !important;
    --checkbox-label-text-color:               #1a1c1e !important;
    --checkbox-label-text-color-selected:      #ffffff !important;
    --checkbox-background-color:               #f3f3f6 !important;
    --checkbox-background-color-selected:      #006a3a !important;
    --radio-circle-color:                      #006a3a !important;
    --radio-circle-color-selected:             #ffffff !important;
    --table-even-background-fill:  #f9f9fc !important;
    --table-odd-background-fill:   #ffffff !important;
    --table-row-focus:             #d9e6da !important;
    --neutral-950: #1a1c1e !important;
    --neutral-900: #1a1c1e !important;
    --neutral-800: #2e3133 !important;
    --neutral-700: #3e4a40 !important;
    --neutral-600: #3e4a40 !important;
    --neutral-500: #6e7a6f !important;
    --neutral-400: #9eab9f !important;
    --neutral-300: #bdcabd !important;
    --neutral-200: #e2e2e5 !important;
    --neutral-100: #f3f3f6 !important;
    --neutral-50:  #f9f9fc !important;
    /* Extra dark-mode kill tokens */
    --background-fill-primary-dark:    #f9f9fc !important;
    --background-fill-secondary-dark:  #f3f3f6 !important;
    --block-background-fill-dark:      #ffffff !important;
    --input-background-fill-dark:      #f3f3f6 !important;
    --body-background-fill-dark:       #f9f9fc !important;
    --body-text-color-dark:            #1a1c1e !important;
    --color-grey-100:  #f3f3f6 !important;
    --color-grey-200:  #e8e8ea !important;
    --color-grey-950:  #1a1c1e !important;
    --color-grey-900:  #1a1c1e !important;
    --color-grey-800:  #2e3133 !important;
    --color-grey-700:  #3e4a40 !important;
}

* { font-family: 'Inter', sans-serif !important; }

/* ── 2. BASE BACKGROUNDS & TEXT ─────────────────────────────────── */
html, body, .gradio-container, #root, main, .main, .wrap, .app {
    background: #f9f9fc !important;
    background-color: #f9f9fc !important;
    color: #1a1c1e !important;
}
.gradio-container { max-width: 1100px !important; margin: 0 auto !important; }

/* Every div/span/p inside Gradio — force light bg by default */
.gradio-container div,
.gradio-container span,
.gradio-container p {
    color: #1a1c1e !important;
}

/* ── 3. BLOCKS & PANELS ─────────────────────────────────────────── */
.block, .gr-block, .gr-box, .panel, .form, .gap, .contain,
.gradio-container > div, .padded, .compact, .stretch {
    background: #ffffff !important;
    background-color: #ffffff !important;
    border-color: rgba(189,202,189,0.6) !important;
    color: #1a1c1e !important;
}

/* ── 4. TABS ────────────────────────────────────────────────────── */
.tabs, .tab-nav, .tabitem { background: #f9f9fc !important; }
.tab-nav { border-bottom: 2px solid #bdcabd !important; }
.tab-nav button {
    font-weight: 600 !important;
    color: #1a1c1e !important;
    background: transparent !important;
    background-color: transparent !important;
    border: none !important;
    padding: 10px 16px !important;
}
.tab-nav button.selected,
.tab-nav button[aria-selected="true"] {
    color: #006a3a !important;
    border-bottom: 3px solid #006a3a !important;
    background: transparent !important;
}

/* ── 5. LABELS ──────────────────────────────────────────────────── */
label, .label-wrap, .label-wrap span, .label-wrap p,
.gradio-container label, .gradio-container label span {
    color: #1a1c1e !important;
    font-weight: 600 !important;
}

/* ── 6. INPUTS & TEXTAREAS ──────────────────────────────────────── */
textarea, input[type="text"], input[type="number"], input[type="email"],
.scroll-hide, .input-wrap textarea, .input-wrap input {
    font-size: 14px !important;
    background: #f3f3f6 !important;
    background-color: #f3f3f6 !important;
    border: 1px solid #bdcabd !important;
    border-radius: 8px !important;
    color: #1a1c1e !important;
}
textarea:focus, input:focus {
    border-color: #006a3a !important;
    box-shadow: 0 0 0 2px rgba(0,106,58,0.15) !important;
    outline: none !important;
    background: #ffffff !important;
}

/* ── 7. PRIMARY BUTTONS ─────────────────────────────────────────── */
button.primary, button[variant="primary"],
.gradio-container button.primary,
.gradio-container button[variant="primary"] {
    background: #006a3a !important;
    background-color: #006a3a !important;
    color: #ffffff !important;
    font-weight: 700 !important;
    border-radius: 10px !important;
    min-height: 44px !important;
    font-size: 14px !important;
    border: none !important;
}
button.primary:hover, button[variant="primary"]:hover,
.gradio-container button.primary:hover {
    background: #00522b !important;
    background-color: #00522b !important;
    color: #ffffff !important;
}
button.primary *, button[variant="primary"] * { color: #ffffff !important; }

/* ── 8. SECONDARY BUTTONS ───────────────────────────────────────── */
button.secondary, button[variant="secondary"],
.gradio-container button.secondary {
    background: #d9e6da !important;
    background-color: #d9e6da !important;
    color: #00522b !important;
    border: 1px solid #bdcabd !important;
    font-weight: 700 !important;
    border-radius: 10px !important;
}
button.secondary *, button[variant="secondary"] * { color: #00522b !important; }

/* ── 9. RADIO & CHECKBOX PILLS ──────────────────────────────────── */
/* Unselected: light grey bg, dark text */
.gradio-container .wrap .wrap,
.gradio-container label.svelte-1p9xokt,
.gradio-container label.svelte-1qxcj04,
.radio-group label, .checkbox-group label,
.gradio-container .radio-group label,
.gradio-container .checkbox-group label {
    background: #f3f3f6 !important;
    background-color: #f3f3f6 !important;
    border: 1.5px solid #bdcabd !important;
    color: #1a1c1e !important;
    border-radius: 8px !important;
}
/* Every span/text node inside unselected pill */
.radio-group label span, .checkbox-group label span,
.gradio-container .radio-group label span,
.gradio-container .checkbox-group label span {
    color: #1a1c1e !important;
}

/* Selected: dark green bg, white text */
.radio-group label.selected, .checkbox-group label.selected,
.gradio-container .radio-group label.selected,
.gradio-container .checkbox-group label.selected,
label.selected, label[class*="selected"] {
    background: #006a3a !important;
    background-color: #006a3a !important;
    border-color: #006a3a !important;
    color: #ffffff !important;
}
.radio-group label.selected span, .checkbox-group label.selected span,
.gradio-container .radio-group label.selected span,
.gradio-container .checkbox-group label.selected span,
label.selected span, label[class*="selected"] span {
    color: #ffffff !important;
}
/* Hide the actual radio dot (we style the pill instead) */
.radio-group input[type="radio"], .checkbox-group input[type="checkbox"] {
    accent-color: #006a3a !important;
}
label.selected input[type="radio"],
label.selected input[type="checkbox"] {
    accent-color: #ffffff !important;
}

/* ── TABLES (Global) ───────────────────────────────────────────── */
/* Force ALL Gradio tables (Dataframe + Examples) to be WHITE bg and BLACK text */
.gradio-container table,
.gradio-container table *,
.gradio-container .dataframe table,
.gradio-container .dataframe table *,
.gradio-container .examples table,
.gradio-container .examples table *,
.gradio-container .gr-samples-table table,
.gradio-container .gr-samples-table table * {
    color: #000000 !important;
    background: #ffffff !important;
    background-color: #ffffff !important;
}

/* Headers */
.gradio-container table thead th,
.gradio-container table thead td,
.gradio-container .examples thead th,
.gradio-container .examples thead td {
    background: #006a3a !important;
    background-color: #006a3a !important;
    color: #000000 !important;
}

/* Body cells */
.gradio-container table tbody td,
.gradio-container table tbody tr,
.gradio-container table tbody tr:nth-child(even),
.gradio-container table tbody tr:nth-child(odd),
.gradio-container .examples tbody td,
.gradio-container .examples tbody tr,
.gradio-container .dataframe tbody td,
.gradio-container .dataframe tbody tr {
    background: #ffffff !important;
    background-color: #ffffff !important;
    color: #000000 !important;
}

/* Hover */
.gradio-container table tbody tr:hover,
.gradio-container .examples tbody tr:hover,
.gradio-container .dataframe tbody tr:hover {
    background: #f3f3f6 !important;
    background-color: #f3f3f6 !important;
    color: #000000 !important;
}

/* Make sure alternating-row dark styles don't win */
.gradio-container tr[class],
.gradio-container td[class],
.gradio-container tbody tr[class] {
    background: #ffffff !important;
    background-color: #ffffff !important;
    color: #000000 !important;
}

/* ── 11. OUTPUT TEXTBOXES (the black box in top-right) ──────────── */
/* Gradio wraps output textboxes in .output-wrap / .scroll-hide */
.output-wrap, .output-wrap *, .scroll-hide,
.gradio-container .block .wrap .wrap,
.gradio-container textarea,
.gradio-container .form {
    background: #f3f3f6 !important;
    background-color: #f3f3f6 !important;
    color: #1a1c1e !important;
}
/* Specifically fix readonly / output textareas */
textarea[readonly], textarea[disabled],
.gradio-container textarea[readonly] {
    background: #f3f3f6 !important;
    background-color: #f3f3f6 !important;
    color: #1a1c1e !important;
}
/* Nuke the black container that wraps the output textbox */
.gradio-container .block,
.gradio-container .block > div,
.gradio-container .block > div > div,
.gradio-container [data-testid="textbox"],
.gradio-container [data-testid="textbox"] > div,
.gradio-container [data-testid="textbox"] textarea,
.gradio-container [data-testid="textbox"] .scroll-hide,
.gradio-container [data-testid="textbox"] .output-wrap {
    background: #f3f3f6 !important;
    background-color: #f3f3f6 !important;
    color: #1a1c1e !important;
}

/* Fix contradiction: ensure any black-ish wrapper behind textbox text uses light text */
.gradio-container [data-testid="textbox"] [style*="background:#000"],
.gradio-container [data-testid="textbox"] [style*="background: #000"],
.gradio-container [data-testid="textbox"] [style*="background:#111"],
.gradio-container [data-testid="textbox"] [style*="background:#222"],
.gradio-container [data-testid="textbox"] [style*="background:#2b"],
.gradio-container [data-testid="textbox"] [style*="background: rgb(0"] {
    color: #1a1c1e !important;
}


/* ── NUCLEAR: Fix dark-vs-light text contrast where needed ─────── */
/* If something is forced DARK, ensure text becomes LIGHT.
   If something is forced LIGHT, ensure text becomes DARK.
   (This prevents cases where we made a dark bg but left dark text.) */
[style*="background: rgb(0"] { background: #f3f3f6 !important; color: #1a1c1e !important; }
[style*="background-color: rgb(0"] { background-color: #f3f3f6 !important; color: #1a1c1e !important; }

/* Dark backgrounds -> light text */
[style*="background:#000"], [style*="background: #000"],
[style*="background:#1a"], [style*="background:#0f"],
[style*="background:#111"], [style*="background:#222"],
[style*="background:#333"], [style*="background:#2b"] {
    background: #1f2326 !important;
    background-color: #1f2326 !important;
    color: #f9f9fc !important;
}

/* Light backgrounds -> dark text */
[style*="background:#fff"], [style*="background: #fff"],
[style*="background:#ffffff"], [style*="background: #ffffff"] {
    background: #ffffff !important;
    background-color: #ffffff !important;
    color: #1a1c1e !important;
}

/* ── RADIO PILLS: catch the actual Svelte dark circle ───────────── */
/* The black circle comes from the radio <input> dot or a ::before pseudo */
.gradio-container input[type="radio"] { accent-color: #006a3a !important; }
/* Unselected pill wrapper — any svelte label wrapping a radio */
.gradio-container label:has(input[type="radio"]) {
    background: #f3f3f6 !important;
    background-color: #f3f3f6 !important;
    border: 1.5px solid #bdcabd !important;
    color: #1a1c1e !important;
    border-radius: 8px !important;
}
.gradio-container label:has(input[type="radio"]) span { color: #1a1c1e !important; }
/* Selected pill */
.gradio-container label:has(input[type="radio"]:checked) {
    background: #006a3a !important;
    background-color: #006a3a !important;
    border-color: #006a3a !important;
    color: #ffffff !important;
}
.gradio-container label:has(input[type="radio"]:checked) span { color: #ffffff !important; }

/* ── EXAMPLES TABLE: kill every dark row ────────────────────────── */
/* Gradio examples use a Svelte table with alternating dark rows */
.gradio-container .examples tbody tr,
.gradio-container .examples tbody td,
.gradio-container table tbody tr,
.gradio-container table tbody td,
/* deep Svelte-scoped selectors */
.gradio-container [class^="svelte-"] tr,
.gradio-container [class^="svelte-"] td {
    background: #ffffff !important;
    background-color: #ffffff !important;
    color: #1a1c1e !important;
}
.gradio-container .examples tbody tr:nth-child(even),
.gradio-container table tbody tr:nth-child(even) {
    background: #f9f9fc !important;
    background-color: #f9f9fc !important;
}
.gradio-container .examples tbody tr:hover,
.gradio-container table tbody tr:hover {
    background: #d9e6da !important;
    background-color: #d9e6da !important;
    cursor: pointer;
}

/* ── 12. HERO BANNER ────────────────────────────────────────────── */
#hero {
    background: linear-gradient(135deg, #006a3a 0%, #00864a 60%, #006d5b 100%) !important;
    color: #ffffff !important;
    padding: 28px 32px;
    border-radius: 12px;
    margin-bottom: 20px;
    box-shadow: 0 4px 20px rgba(0,106,58,0.2);
}
#hero *, #hero h1, #hero p, #hero div, #hero span {
    color: #ffffff !important;
    background: transparent !important;
}
#hero h1 { font-size: 32px; font-weight: 700; margin: 0 0 6px; }
#hero p  { font-size: 15px; opacity: 0.92; }

/* ── 13. STATS STRIP ────────────────────────────────────────────── */
.metric-strip {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    margin: 0 0 20px;
}
.metric {
    border-radius: 10px;
    padding: 12px 16px;
    background: #ffffff !important;
    background-color: #ffffff !important;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.metric strong { display: block; color: #006a3a !important; font-size: 14px; font-weight: 700; margin-bottom: 2px; }
.metric span   { font-size: 13px; color: #1a1c1e !important; }

/* ── 14. MARKDOWN / PROSE ───────────────────────────────────────── */
.gradio-container .prose *, .gradio-container .prose h1,
.gradio-container .prose h2, .gradio-container .prose h3,
.gradio-container h1, .gradio-container h2, .gradio-container h3,
.gradio-container p, .gradio-container span {
    color: #1a1c1e !important;
}

/* ── 15. MISC ───────────────────────────────────────────────────── */
footer { display: none !important; }
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-thumb { background: #bdcabd; border-radius: 3px; }

@media (max-width: 760px) {
    .metric-strip { grid-template-columns: 1fr 1fr; }
    #hero h1 { font-size: 24px; }
}
/* ── EXAMPLES FIX ─────────────────────────────────────────────── */
.gradio-container .examples,
.gradio-container .examples *,
.gradio-container .examples table,
.gradio-container .examples table *,
.gradio-container .examples tbody,
.gradio-container .examples tbody *,
.gradio-container .examples tr,
.gradio-container .examples td,
.gradio-container .examples th,
.example-wrap,
.example-wrap * {
    background: #ffffff !important;
    background-color: #ffffff !important;
    color: #000000 !important;
}

.gradio-container .examples thead th,
.gradio-container .examples thead td {
    background: #006a3a !important;
    background-color: #006a3a !important;
    color: #ffffff !important;
    font-weight: 700 !important;
}

.gradio-container .examples tbody tr:hover {
    background: #f3f3f6 !important;
    background-color: #f3f3f6 !important;
}
"""


def calculate_profit_and_track(cost_price, selling_price, state):
    result = calculate_profit(cost_price, selling_price)
    if cost_price > 0 and selling_price > 0 and selling_price >= cost_price:
        profit = selling_price - cost_price
        margin = round((profit / selling_price) * 100, 2)
        state = update_state(state, "profit", {
            "cost": cost_price, "selling": selling_price,
            "profit": profit, "margin": margin
        })
    return result, state


def analyze_shop_health_and_track(revenue, profit_amt, problem, state):
    result = analyze_shop_health(revenue, profit_amt, problem)
    try:
        rev = float(revenue)
        prof = float(profit_amt)
        if rev > 0:
            margin = round((prof / rev) * 100, 2)
            score_match = re.search(r'(\d+)/100', result)
            score = int(score_match.group(1)) if score_match else 50
            state = update_state(state, "health", {
                "revenue": rev, "profit_amt": prof,
                "margin": margin, "score": score
            })
    except Exception:
        pass
    return result, state


def generate_invoice_and_track(customer_name, items_text, state):
    result = generate_invoice(customer_name, items_text)
    items = parse_items(items_text)
    if items:
        total = sum(qty * price for _, qty, price in items)
        state = update_state(state, "invoice", {"total_value": total})
    return result, state


with gr.Blocks(title="Dukaan Dost") as demo:
    session_state = gr.State(value=init_state)
    gr.HTML("""
        <div id="hero">
          <h1>🏪 Dukaan Dost</h1>
          <p>Pakistan ke local shopkeepers ka AI assistant — WhatsApp replies, invoices, profit, inventory aur bahut kuch.</p>
        </div>
        <div class="metric-strip">
          <div class="metric"><strong>💬 WhatsApp-ready</strong><span>Instant customer replies</span></div>
          <div class="metric"><strong>🧮 Profit & Invoices</strong><span>Rs. mein hisaab</span></div>
          <div class="metric"><strong>📦 Vision AI</strong><span>Inventory + Product Ads</span></div>
          <div class="metric"><strong>🎙️ Voice + Dashboard</strong><span>Bol ke poochho</span></div>
        </div>
    """)

    with gr.Tab("WhatsApp Reply"):
        with gr.Row():
            with gr.Column(scale=2):
                customer_message = gr.Textbox(
                    label="Customer ka message",
                    lines=4,
                    placeholder="e.g. Delivery kab hogi?",
                )
                with gr.Row():
                    whatsapp_tone = gr.Radio(
                        choices=["Friendly", "Formal", "Casual"],
                        label="Tone",
                        value="Friendly",
                    )
                    whatsapp_language = gr.Radio(
                        choices=["Roman Urdu", "Urdu", "English"],
                        label="Language",
                        value="Roman Urdu",
                    )
                generate_reply_button = gr.Button("Reply Generate Karein", variant="primary")
                gr.Examples(
                    examples=WHATSAPP_EXAMPLES,
                    inputs=[customer_message, whatsapp_tone, whatsapp_language],
                )
            with gr.Column(scale=2):
                whatsapp_reply = gr.Textbox(label="Aap ka reply", lines=8)

        generate_reply_button.click(
            fn=generate_whatsapp_reply,
            inputs=[customer_message, whatsapp_tone, whatsapp_language],
            outputs=whatsapp_reply,
        )

    with gr.Tab("Supplier Message"):
        with gr.Row():
            with gr.Column(scale=2):
                supplier_request = gr.Textbox(
                    label="Supplier ko kya chahiye?",
                    lines=4,
                    placeholder="e.g. Need 10 cartons milk urgently",
                )
                supplier_language = gr.Radio(
                    choices=["Roman Urdu", "Urdu", "English"],
                    label="Language",
                    value="Roman Urdu",
                )
                generate_supplier_button = gr.Button("Message Banao", variant="primary")
                SUPPLIER_EXAMPLES = [
                    ["I need 100 kg rice from Lahore suppliers", "English"],
                    ["Find wholesale sugar suppliers", "English"],
                    ["مجھے چاول کے سپلائرز چاہیے", "Urdu"]
                ]
                gr.Examples(
                    examples=SUPPLIER_EXAMPLES,
                    inputs=[supplier_request, supplier_language],
                )
            with gr.Column(scale=2):
                supplier_message = gr.Textbox(label="Supplier Message", lines=9)

        generate_supplier_button.click(
            fn=generate_supplier_message,
            inputs=[supplier_request, supplier_language],
            outputs=supplier_message,
        )

    with gr.Tab("Profit Calculator"):
        with gr.Row():
            with gr.Column(scale=1):
                cost_price = gr.Number(label="Cost Price (Rs.)", value=0, minimum=0)
                selling_price = gr.Number(label="Selling Price (Rs.)", value=0, minimum=0)
                calculate_button = gr.Button("Calculate", variant="primary")
                gr.Examples(examples=PROFIT_EXAMPLES, inputs=[cost_price, selling_price])
            with gr.Column(scale=2):
                profit_result = gr.Textbox(label="Result", lines=7)

        calculate_button.click(
            fn=calculate_profit_and_track,
            inputs=[cost_price, selling_price, session_state],
            outputs=[profit_result, session_state],
        )
    with gr.Tab("Shop Doctor"):

        with gr.Row():

            with gr.Column(scale=1):

                monthly_revenue = gr.Number(
                    label="Monthly Revenue (Rs.)",
                    value=150000
                )

                monthly_profit = gr.Number(
                    label="Monthly Profit (Rs.)",
                    value=18000
                )

                business_problem = gr.Textbox(
                    label="Biggest Business Problem",
                    lines=3,
                    placeholder="e.g. Milk sales are dropping"
                )

                doctor_button = gr.Button(
                    "Analyze Business",
                    variant="primary"
                )

            with gr.Column(scale=2):

                doctor_output = gr.Textbox(
                    label="Business Analysis",
                    lines=12,
                    buttons=["copy"]
                )

        doctor_button.click(
            fn=analyze_shop_health_and_track,
            inputs=[monthly_revenue, monthly_profit, business_problem, session_state],
            outputs=[doctor_output, session_state],
        )
    with gr.Tab("Invoice Maker"):
        with gr.Row():
            with gr.Column(scale=2):
                customer_name = gr.Textbox(label="Customer ka naam", placeholder="e.g. Ali")
                invoice_items = gr.Textbox(
                    label="Items (qty item price)",
                    lines=5,
                    placeholder="2 bread 120, 1 milk 220, 3 eggs 30",
                )
                generate_invoice_button = gr.Button("Invoice Banao", variant="primary")
                gr.Examples(examples=INVOICE_EXAMPLES, inputs=[customer_name, invoice_items], cache_examples=False)
            with gr.Column(scale=2):
                invoice_output = gr.Textbox(label="Invoice", lines=12)

        generate_invoice_button.click(
            fn=generate_invoice_and_track,
            inputs=[customer_name, invoice_items, session_state],
            outputs=[invoice_output, session_state],
        )

    with gr.Tab("Inventory Scanner"):
        with gr.Row():
            with gr.Column(scale=1):
                shelf_image = gr.Image(
                    label="Shelf/Stock ki photo upload karein",
                    type="filepath",
                )
                scan_button = gr.Button("Scan Inventory", variant="primary")
            with gr.Column(scale=2):
                inventory_output = gr.Textbox(
                    label="Inventory Report",
                    lines=14,
                    buttons=["copy"],
                )

        scan_button.click(
            fn=analyze_inventory,
            inputs=[shelf_image],
            outputs=[inventory_output],
        )

    with gr.Tab("Voice Assistant"):
        gr.HTML("""
<style>
#voice-recorder { font-family: 'Inter', sans-serif; padding: 8px 0; }
#voice-recorder .vr-row { display: flex; gap: 12px; align-items: flex-start; flex-wrap: wrap; }
#voice-recorder .vr-left { flex: 0 0 280px; }
#voice-recorder .vr-right { flex: 1; min-width: 260px; }
.vr-label { font-size: 13px; font-weight: 600; color: #1a1c1e; margin-bottom: 6px; }
.vr-lang { display: flex; gap: 8px; margin-bottom: 14px; flex-wrap: wrap; }
.vr-lang input[type=radio] { display: none; }
.vr-lang label { padding: 6px 14px; border-radius: 20px; border: 1.5px solid #bdcabd;
  font-size: 13px; cursor: pointer; background: #f3f3f6; color: #1a1c1e; transition: all .15s; }
.vr-lang input[type=radio]:checked + label { background: #006a3a; border-color: #006a3a; color: #ffffff; font-weight: 700; }
#vr-btn-record { width: 100%; padding: 11px; border-radius: 10px; border: none; cursor: pointer;
  font-size: 15px; font-weight: 700; background: #006a3a; color: #fff; margin-bottom: 10px; transition: background .15s; }
#vr-btn-record.recording { background: #c0392b; }
#vr-btn-record:disabled { background: #a0b0a0; cursor: not-allowed; }
#vr-btn-submit { width: 100%; padding: 11px; border-radius: 10px; border: none; cursor: pointer;
  font-size: 15px; font-weight: 700; background: #006a3a; color: #fff; transition: background .15s; }
#vr-btn-submit:disabled { background: #a0b0a0; cursor: not-allowed; }
#vr-status { font-size: 12px; color: #1a1c1e; margin-bottom: 10px; min-height: 18px; }
#vr-audio-preview { width: 100%; margin-bottom: 10px; display: none; }
.vr-box { background: #fff; border: 1px solid rgba(189,202,189,0.5); border-radius: 10px;
  padding: 12px 14px; min-height: 60px; font-size: 14px; color: #1a1c1e;
  white-space: pre-wrap; word-break: break-word; margin-bottom: 10px; }
.vr-box.tall { min-height: 140px; }
</style>
<div id="voice-recorder">
  <div class="vr-row">
    <div class="vr-left">
      <div class="vr-label">Bolne ki language</div>
      <div class="vr-lang">
        <input type="radio" name="vr_lang" id="vrl_roman" value="Roman Urdu" checked>
        <label for="vrl_roman">Roman Urdu</label>
        <input type="radio" name="vr_lang" id="vrl_urdu" value="Urdu">
        <label for="vrl_urdu">Urdu</label>
        <input type="radio" name="vr_lang" id="vrl_en" value="English">
        <label for="vrl_en">English</label>
      </div>
      <button id="vr-btn-record">Mic ON — Recording shuru karein</button>
      <div id="vr-status">Tayar hai. Record karein.</div>
      <audio id="vr-audio-preview" controls></audio>
      <button id="vr-btn-submit" disabled>Jawab Do</button>
    </div>
    <div class="vr-right">
      <div class="vr-label">Aap ne kya kaha (transcript)</div>
      <div class="vr-box" id="vr-transcript">—</div>
      <div class="vr-label">Dukaan Dost ka jawab</div>
      <div class="vr-box tall" id="vr-response">—</div>
    </div>
  </div>
</div>
<script>
(function() {
  var audioBlob = null;
  var btnRec = document.getElementById('vr-btn-record');
  var btnSub = document.getElementById('vr-btn-submit');
  var status  = document.getElementById('vr-status');
  var preview = document.getElementById('vr-audio-preview');
  var elTrans = document.getElementById('vr-transcript');
  var elResp  = document.getElementById('vr-response');
  var isRecording = false;
  var mediaRecorder, stream, audioCtx, gainNode, dest;

  btnRec.onclick = async function() {
    if (isRecording) {
      mediaRecorder.stop();
      return;
    }
    try {
      stream = await navigator.mediaDevices.getUserMedia({ audio: true, video: false });

      // Web Audio: route mic -> gain (4x boost) -> destination for recording
      audioCtx = new (window.AudioContext || window.webkitAudioContext)();
      var source = audioCtx.createMediaStreamSource(stream);
      gainNode = audioCtx.createGain();
      gainNode.gain.value = 4.0;
      dest = audioCtx.createMediaStreamDestination();
      source.connect(gainNode);
      gainNode.connect(dest);

      var chunks = [];
      mediaRecorder = new MediaRecorder(dest.stream);
      mediaRecorder.ondataavailable = function(e) { if (e.data.size > 0) chunks.push(e.data); };
      mediaRecorder.onstop = function() {
        stream.getTracks().forEach(function(t) { t.stop(); });
        audioCtx.close();
        audioBlob = new Blob(chunks, { type: mediaRecorder.mimeType || 'audio/webm' });
        preview.src = URL.createObjectURL(audioBlob);
        preview.style.display = 'block';
        btnRec.textContent = 'Dobara Record Karein';
        btnRec.classList.remove('recording');
        btnSub.disabled = false;
        isRecording = false;
        status.textContent = 'Recording tayyar hai. Preview sun kar "Jawab Do" dabayein.';
      };
      mediaRecorder.start();
      isRecording = true;
      btnRec.textContent = 'STOP — Recording band karein';
      btnRec.classList.add('recording');
      btnSub.disabled = true;
      status.textContent = 'Recording ho rahi hai... (awaaz clearly bolein)';
      elTrans.textContent = '—';
      elResp.textContent = '—';
    } catch(err) {
      status.textContent = 'Mic kaam nahi kar raha: ' + err.message;
    }
  };

  btnSub.onclick = async function() {
    if (!audioBlob) return;
    btnSub.disabled = true;
    btnRec.disabled = true;
    status.textContent = 'Bhaij raha hai...';
    elTrans.textContent = '...';
    elResp.textContent = '...';
    var lang = document.querySelector('input[name=vr_lang]:checked').value;
    var ext = (audioBlob.type.includes('webm')) ? 'webm' : 'wav';
    var fd = new FormData();
    fd.append('audio', audioBlob, 'recording.' + ext);
    fd.append('language', lang);
    try {
fetch('/api/voice', { method: 'POST', body: fd }).catch((e)=>{ console.error(e); throw e; });
      var data = await res.json();
      elTrans.textContent = data.transcript || '—';
      elResp.textContent  = data.response  || '—';
      status.textContent  = 'Jawab aa gaya!';
    } catch(e) {
      status.textContent = 'Network error: ' + e.message;
      elTrans.textContent = '—';
      elResp.textContent  = 'Server se connection nahi. Reload karein.';
    }
    btnSub.disabled = false;
    btnRec.disabled = false;
  };
})();
</script>
""")

    with gr.Tab("Udhaar Tracker"):
        gr.Markdown("### Udhaar (Credit) Tracker\nCustomers ka udhaar yahan record karein. Data session tak rehta hai.")
        with gr.Row():
            u_name = gr.Textbox(label="Customer Name", placeholder="Ali Bhai", lines=1, scale=2)
            u_amount = gr.Number(label="Amount (Rs.)", value=500, scale=1)
            u_note = gr.Textbox(label="Note", placeholder="Bread + Milk", lines=1, scale=2)
        u_btn = gr.Button("Add Udhaar", variant="primary")
        u_state = gr.State([])
        u_display = gr.Dataframe(
            headers=["#", "Name", "Amount (Rs.)", "Note"],
            label="Udhaar Ledger",
            interactive=False,
        )
        u_total = gr.Textbox(label="Total Udhaar", interactive=False)

        def _add_udhaar(name, amount, note, records):
            if not name.strip():
                return records, [[i+1, r["name"], r["amount"], r["note"]] for i, r in enumerate(records)], f"Rs. {sum(r['amount'] for r in records):,.0f}"
            records = records + [{"name": name.strip(), "amount": amount, "note": note.strip()}]
            table = [[i+1, r["name"], r["amount"], r["note"]] for i, r in enumerate(records)]
            total = f"Rs. {sum(r['amount'] for r in records):,.0f}"
            return records, table, total

        u_btn.click(_add_udhaar, inputs=[u_name, u_amount, u_note, u_state], outputs=[u_state, u_display, u_total])

    with gr.Tab("Product Ad"):
        gr.Markdown("### Product Ad Generator\nProduct ki photo se Facebook/WhatsApp ke liye catchy ad banao.")
        with gr.Row():
            with gr.Column(scale=1):
                pd_img = gr.Image(label="Product Photo", type="filepath")
                pd_lang = gr.Radio(["Roman Urdu", "Urdu", "English"], value="Roman Urdu", label="Language")
                pd_btn = gr.Button("Ad Generate Karein", variant="primary")
            with gr.Column(scale=2):
                pd_out = gr.Textbox(label="Generated Ad", lines=8)
        pd_btn.click(_generate_product_ad, inputs=[pd_img, pd_lang], outputs=[pd_out])

    with gr.Tab("Dashboard"):
        gr.Markdown("Use Profit Calculator, Shop Doctor, and Invoice Maker to populate the dashboard. Then click Refresh.")
        refresh_button = gr.Button("Refresh Dashboard", variant="primary")
        dashboard_metrics = gr.HTML(value='<p style="color:#6e7a6f;font-family:Inter,sans-serif;">No data yet. Use other tabs first, then click Refresh.</p>')
        dashboard_chart = gr.Plot(label="Profit Margin Chart")

        refresh_button.click(
            fn=render_dashboard,
            inputs=[session_state],
            outputs=[dashboard_metrics, dashboard_chart],
        )


if __name__ == "__main__":
    demo.launch(share=False, show_error=True, theme=THEME, css=CUSTOM_CSS)