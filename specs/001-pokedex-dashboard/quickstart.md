# Quickstart: Pokedex Dashboard

## Prerequisites
- Python 3.10+ installed locally.
- `data/Pokemon.csv` and `data/images/` available at the repository root.

## Setup
1. Install dependencies:

```bash
pip install streamlit pandas plotly pillow
```

2. Verify that the dataset exists:

```bash
ls data/Pokemon.csv
ls data/images | head
```

## Run the dashboard locally

```bash
streamlit run specs/001-pokedex-dashboard/pokedex_dashboard.py
```

## Expected outcome
- The browser opens a local dashboard app.
- One Pokémon can be selected from a dropdown or selector.
- The selected Pokémon's image and main stats appear on screen.
- A short exploratory section shows at least one dataset chart, such as stat distribution or generation coverage.

## Validation
- Confirm the displayed Pokémon image file is loaded from `data/images/`.
- Confirm each stat shown on the dashboard matches the source row in `data/Pokemon.csv`.
- Confirm the exploratory chart is generated from the same dataset.

## Notes
- This feature is intentionally local and notebook/dashboard oriented; it is not a deployed web service.
- If Pokémon images are missing, the dashboard should indicate that gracefully rather than crash.
