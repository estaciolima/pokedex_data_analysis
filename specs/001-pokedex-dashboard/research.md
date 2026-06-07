# Research: Pokedex Dashboard

## Decision: Use Streamlit for the dashboard

**Rationale**: The user requested a notebook-based dashboard experience that runs locally. Streamlit supports interactive data exploration and simple dashboard rendering without requiring deployment.

**Alternatives considered**:
- Jupyter notebook widgets: would support exploration but is less polished for a dashboard feel.
- Standalone web app frameworks: too heavy for a lightweight local dashboard requirement.

## Decision: Use pandas for CSV loading and Plotly for charts

**Rationale**: pandas is the standard data analysis tool for CSV-based datasets, and Plotly provides flexible, creative charts that can be embedded in a notebook or Streamlit app.

**Alternatives considered**:
- Pure Matplotlib: viable but less expressive for interactive notebooks.
- Seaborn: good for static plots, but Plotly better supports the requested creative chart style.

## Decision: Map images by normalized Pokémon name

**Rationale**: The dataset images are stored in `data/images` with filenames containing Pokémon names. Normalizing names to lowercase and matching common characters keeps the lookup deterministic and avoids manual remapping.

**Alternatives considered**:
- Building a manual image lookup table: more work and unnecessary if names align closely.
- Embedding images in the notebook as static assets: unnecessary because the image files already exist locally.

## Decision: Keep the dashboard concise and dataset-focused

**Rationale**: The user explicitly asked for a notebook that is not too long and includes a simple Pokedex-style dashboard. The implementation should therefore prioritize a clean one-Pokémon view and a brief exploratory chart section.

**Alternatives considered**:
- Full multi-page app: exceeds the requested simplicity.
- Minimal static report: would not deliver the interactive Pokémon selection experience.
