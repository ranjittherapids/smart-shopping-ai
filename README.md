# Smart Shopping AI

Smart Shopping Decision Assistant — an ML-powered Streamlit app that helps users decide whether a purchase is financially safe using predictive safety and regret scores.

## What it does

The app takes product and personal financial details (price, salary, monthly expenses, usage frequency, category, and a 5-question need assessment) and predicts:

- **Financial Safety** — how safe the purchase is given your income/expenses
- **Regret** — likelihood of regretting the purchase
- **Cost per Use** — effective cost each time you use the item

It then surfaces a prescriptive action (buy now, think twice, or avoid), a feature-importance bar chart explaining the score, and a simulated delay scenario showing how waiting would improve safety.

## How it works

- `data_generation.py` — generates a synthetic shopping dataset (2,000 rows) with derived safety/regret targets
- `model.py` — trains two `Ridge` regression models (safety, regret) and saves them to `model.pkl`
- `app.py` — Streamlit UI that loads `model.pkl`, collects user inputs, runs predictions, and renders results

## Project structure

```
smart-shopping-ai/
├── app.py              # Streamlit application
├── model.py            # Model training (safety + regret Ridge regressors)
├── data_generation.py  # Synthetic dataset generator
├── shopping_data.csv   # Generated training dataset
├── pyproject.toml      # uv project config & dependencies
├── uv.lock             # Locked dependency versions
├── .gitignore          # Ignores .venv/, *.pkl, __pycache__/, .env
└── README.md           # This file
```

## Tech stack

- Python 3.15+
- [Streamlit](https://streamlit.io) — UI
- [pandas](https://pandas.pydata.org) / [numpy](https://numpy.org) — data handling
- [scikit-learn](https://scikit-learn.org) — Ridge regression models
- [uv](https://github.com/astral-sh/uv) — package management

## Setup

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then:

```powershell
# Create venv and install dependencies
uv sync

# Train models (generates model.pkl)
uv run python model.py

# Run the app
uv run streamlit run app.py
```

## Deployment

Push to GitHub:

```powershell
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/<your-username>/<repo-name>.git
git branch -M main
git push -u origin main
```

`.venv/`, `model.pkl`, and `__pycache__/` are gitignored. After cloning, run `uv sync` and `uv run python model.py` to regenerate the model before launching the app.

## License

MIT
