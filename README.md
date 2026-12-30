# Smart Shopping Assistant

ML-powered Streamlit app that helps users decide whether a purchase fits their monthly budget.

## What it does

Enter product price, expected monthly usage, monthly income, and monthly expenses. The app trains/predicts a "safety" score (0–1) using a Ridge regression model and shows a recommendation:

- 🟢 **You can consider buying** — safety ≥ 0.60
- 🟡 **Think before buying** — 0.35 ≤ safety < 0.60
- 🔴 **Better to wait** — safety < 0.35

Also shows cost per use and money left monthly.

## Files

- `app.py` — Streamlit UI
- `model.py` — trains Ridge model, saves `model.pkl`
- `data_generation.py` — generates synthetic `shopping_data.csv`
- `shopping_data.csv` — training data
- `model.pkl` — serialized model

## Setup

```bash
pip install -e .
```

Or with uv:

```bash
uv sync
```

## Run

Generate data and train model (first run):

```bash
python data_generation.py
python model.py
```

Launch app:

```bash
streamlit run app.py
```

## Dependencies

streamlit, pandas, numpy, scikit-learn (Python ≥ 3.9).

## Deploy (free, public URL)

1. Push this folder to a public GitHub repo.
2. Go to https://share.streamlit.io → New app → select repo, branch `main`, main file `app.py`.
3. Deploy. Streamlit Cloud installs from `requirements.txt`.

Ensure `model.pkl` and `shopping_data.csv` are committed so the app runs without training.