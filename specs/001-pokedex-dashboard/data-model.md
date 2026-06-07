# Data Model: Pokedex Dashboard

## Entities

### Pokémon Record
- **source**: `data/Pokemon.csv`
- **fields**:
  - `Name` (string)
  - `Type 1` (string)
  - `Type 2` (string, optional)
  - `HP` (integer)
  - `Attack` (integer)
  - `Defense` (integer)
  - `Sp. Atk` (integer)
  - `Sp. Def` (integer)
  - `Speed` (integer)
  - `Total` (integer)
  - `Generation` (integer)
  - `Legendary` (boolean or equivalent)

### Image Resource
- **source**: files in `data/images/`
- **fields**:
  - `image_path` (string)
  - `pokemon_name` (string)
- **relationship**: Each Image Resource is matched to a Pokémon Record by a normalized name key.

### Dashboard View
- `selected_pokemon` (string)
- `display_image` (string or placeholder)
- `main_stats` (HP, Attack, Defense, Speed, Total)
- `types` (one or two values)
- `generation` (integer)
- `legendary_status` (boolean)

### Exploratory Chart Metrics
- `stat_distribution` (aggregated values for HP, Attack, Defense, Speed, or Total)
- `generation_breakdown` (count of Pokémon per generation)
- `type_frequency` (optional summary of type counts)

## Validation Rules
- The Pokémon Record table must load successfully from the CSV.
- Pokémon names must normalize to match available image filenames or fall back to a placeholder image.
- Main stats shown on the dashboard must match the raw dataset values for the selected record.
- The exploratory charts must derive values from the same loaded dataset.
