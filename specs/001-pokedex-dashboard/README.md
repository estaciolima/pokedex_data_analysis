# Pokemon Pokedex Dashboard

A Streamlit-based dashboard for exploring and analyzing the Pokemon dataset.

## Project Overview

This dashboard provides an interactive way to explore individual Pokemon and their statistics, along with exploratory analysis of trends in the dataset.

## Features

- **Pokemon Viewer**: Select and view individual Pokemon with their image, types, and main stats
- **Dataset Explorer**: View trends and patterns across the entire dataset
- **Reproducible Pipeline**: All analysis is fully reproducible from the raw CSV data and images

## Data Sources

### Pokemon Dataset (data/Pokemon.csv)

- **Source**: Public Pokemon dataset
- **Records**: 800 Pokemon across 7 generations
- **Columns**: Pokemon ID, Name, Type 1, Type 2, Stats (HP, Attack, Defense, Sp. Atk, Sp. Def, Speed, Total), Generation, Legendary status
- **Format**: CSV
- **Assumptions**:
  - Type 1 is always present; Type 2 is optional
  - All numeric stats are non-negative integers
  - Generation is an integer (1-7)
  - Legendary is a boolean flag
  - Names are unique (no duplicate Pokemon)

### Pokemon Images (data/images/)

- **Location**: `data/images/` directory
- **Format**: PNG, JPG, GIF
- **Naming Convention**: Lowercase normalized Pokemon names
  - Spaces converted to hyphens: "Mr. Mime" → "mr-mime"
  - Special characters handled: "Nidoran♀" → "nidoran-f"
  - Dots removed: "Type: Null" → "type-null"
- **Fallback**: If image not found, dashboard displays a message instead of breaking

## Architecture

### Core Modules

1. **data_loader.py**: Loads and parses Pokemon.csv
   - `PokemonDataLoader`: Main class for dataset access
   - Validates required columns and data types
   - Provides query methods: `get_all_pokemon()`, `get_pokemon_by_name()`, `get_pokemon_names()`

2. **image_utils.py**: Resolves and loads Pokemon images
   - `ImageResolver`: Handles image file operations
   - `normalize_name()`: Converts Pokemon names to image filenames
   - Image caching for performance
   - Support for multiple image formats

3. **data_validation.py**: Ensures dataset integrity
   - `DataValidator`: Validates CSV structure and content
   - Checks image coverage
   - Generates reproducibility reports

4. **streamlit_app.py**: Main dashboard application
   - Pokemon selector and viewer
   - Stats display and formatting
   - Exploratory charts and analysis
   - Type and generation information

## Reproducibility Guarantee

This implementation ensures reproducible results through:

1. **Consistent Data Loading**: CSV is always loaded in the same way with consistent column validation
2. **Deterministic Name Matching**: Image lookup uses deterministic normalization
3. **No External Data**: All data is self-contained in the project
4. **Validation Tests**: Included validation script confirms end-to-end reproducibility

## Technology Stack

- **Python 3.10+**: Base language
- **Streamlit**: Interactive web dashboard framework
- **Pandas**: Data manipulation and analysis
- **Plotly**: Interactive visualizations
- **Pillow**: Image loading and display

## Setup

1. Create Python 3.10+ virtual environment
2. Install dependencies: `pip install -r requirements.txt`
3. Ensure `data/Pokemon.csv` and `data/images/` directory are in place
4. Run dashboard: `streamlit run streamlit_app.py`

## Development Notes

- All implementation files are in `specs/001-pokedex-dashboard/`
- Data assets remain at project root in `data/` directory
- No external APIs or network calls required
- Single-user local dashboard (not for production deployment)

## File Manifest

```
specs/001-pokedex-dashboard/
├── streamlit_app.py          # Main dashboard application
├── data_loader.py            # CSV data loading
├── image_utils.py            # Image handling
├── data_validation.py        # Data validation utilities
├── pokemon_record.py         # Pokemon data structure
├── exploration.py            # Exploratory analysis
├── validate_reproducibility.py # End-to-end reproducibility test
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── DATA_PIPELINE.md          # Data pipeline documentation
├── DEPLOYMENT.md             # Deployment instructions
└── spec.md                   # Feature specification
```
