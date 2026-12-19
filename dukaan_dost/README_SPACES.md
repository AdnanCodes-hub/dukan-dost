# Dukaan Dost — Hugging Face Spaces (Gradio)

This project is a Gradio app. For Hugging Face Spaces you can deploy it by running `dukaan_dost/app.py`.

## Option A (recommended): Use Gradio app directly
### 1) Create a new Space
- Go to https://huggingface.co/new-space
- Select **Gradio**

### 2) Configure Space
- **Repository**: this repo
- **Entry point**: `dukaan_dost/app.py`
- **Working directory**: root of repo (or leave default)

### 3) Secrets (optional)
If you want AI features (WhastApp/Supplier/Vision/Voice), add:
- `GROQ_API_KEY`

## Option B: Deploy FastAPI wrapper
This repo also has a FastAPI server (`dukaan_dost/server.py`) that mounts Gradio at `/app`.
That approach may require a container-like setup depending on the Space type.

If you want this approach, create the Space as **Docker** and use a Dockerfile.

## Local run (to verify before deploying)
```bash
pip install -r dukaan_dost/requirements.txt
python dukaan_dost/app.py
```

Then open the shown localhost URL and confirm the core tabs work.
