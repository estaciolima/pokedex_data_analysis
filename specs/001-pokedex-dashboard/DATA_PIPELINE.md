# Data Pipeline Documentation

## Overview

The Pokemon Pokedex Dashboard uses a fully reproducible data pipeline that loads and processes data from CSV sources and image files.

## Data Sources

### Pokemon Dataset (data/Pokemon.csv)

**Location**: `data/Pokemon.csv`  
**Format**: CSV (comma-separated values)  
**Records**: 800 Pokemon  
**Encoding**: UTF-8

**Columns**:
- `#`: Pokemon ID (integer, 1-800)
- `Name`: Pokemon name (string)
- `Type 1`: Primary type (string, required)
- `Type 2`: Secondary type (string, optional - may be empty/NaN)
- `HP`: Hit Points stat (integer, 0-255)
- `Attack`: Attack stat (integer, 0-255)
- `Defense`: Defense stat (integer, 0-255)
- `Sp. Atk`: Special Attack stat (integer, 0-255)
- `Sp. Def`: Special Defense stat (integer, 0-255)
- `Speed`: Speed stat (integer, 0-255)
- `Total`: Sum of all stats (integer)
- `Generation`: Release generation (integer, 1-7)
- `Legendary`: Whether Pokemon is legendary (boolean)

**Assumptions**:
- All rows contain valid Pokemon data
- Type 1 is always present and non-empty
- Type 2 may be empty/NaN for single-type Pokemon
- All numeric stats are non-negative integers within range 0-255
- Total stat is the sum of the six main stats (HP, ATK, DEF, SpA, SpD, SPD)
- Names are unique (no duplicate entries)
- Generation is a valid integer 1-7
- Legendary flag is boolean true/false

### Image Directory (data/images/)

**Location**: `data/images/`  
**Formats Supported**: PNG, JPG, JPEG, GIF  
**Naming Convention**: Lowercase normalized Pokemon names

**Name Normalization Rules**:
- Convert to lowercase
- Replace spaces with hyphens: `Mr. Mime` → `mr-mime`
- Handle special characters:
  - `♀` becomes `-f`: `Nidoran♀` → `nidoran-f`
  - `♂` becomes `-m`: `Nidoran♂` → `nidoran-m`
  - `.` is removed: `Type. Null` → `type-null` (after space conversion)
  - `:` is removed: `Type: Null` → `type-null` (after space conversion)
- Remove any remaining non-alphanumeric characters except hyphens
- Remove leading/trailing hyphens

**Examples**:
- `Bulbasaur` → `bulbasaur.png`
- `Mr. Mime` → `mr-mime.png`
- `Nidoran♀` → `nidoran-f.png`
- `Type: Null` → `type-null.png`

**Fallback Behavior**:
- If image file not found, dashboard displays "No image available" message
- Missing images do not break dashboard functionality
- Image load errors are logged and caught gracefully

## Processing Pipeline

### 1. Data Loading (data_loader.py)

**Module**: `PokemonDataLoader`

**Process**:
1. Read CSV file from `data/Pokemon.csv`
2. Validate that all required columns are present
3. Check for missing values in critical columns
4. Return DataFrame with all 800 Pokemon records

**Validation Checks**:
- File exists and is readable
- All required columns present: `#`, `Name`, `Type 1`, `Type 2`, `HP`, `Attack`, `Defense`, `Sp. Atk`, `Sp. Def`, `Speed`, `Total`, `Generation`, `Legendary`
- No missing values in critical columns: `Name`, `Type 1`, `HP`, `Attack`, `Defense`, `Speed`, `Total`

**Caching**: DataFrame is loaded once and cached in memory for performance

### 2. Image Resolution (image_utils.py)

**Module**: `ImageResolver`

**Process**:
1. Normalize Pokemon name using standardized rules
2. Search image directory for matching file (PNG, JPG, JPEG, GIF)
3. Load image into memory (PIL Image object)
4. Cache loaded images to avoid repeated disk reads

**Normalization Function**: `normalize_name(pokemon_name: str) -> str`

**Error Handling**:
- Non-existent files return None gracefully
- Image load failures return None (logged)
- Missing images do not crash the application

### 3. Data Validation (data_validation.py)

**Module**: `DataValidator`

**Validation Checks**:
- CSV integrity: correct structure, no empty files, no duplicates
- Pokemon validation: stats present and valid, types correct
- Image coverage: count and percentage of Pokemon with available images

**Output**: Structured validation report with errors and warnings

### 4. Record Structure (pokemon_record.py)

**Module**: `PokemonRecord`

**Purpose**: Type-safe container for individual Pokemon data

**Conversion**: Creates structured record from flat CSV row
- Handles missing Type 2 values
- Type-converts string columns to proper types
- Provides utility methods for stats grouping

## Reproducibility Guarantees

### Determinism

1. **CSV Loading**: Always loads same file in same way
   - No random sampling
   - No data shuffling
   - Same validation logic
   - Results cached and identical on reload

2. **Name Matching**: Deterministic normalization
   - Same input always produces same normalized name
   - No ambiguity in character handling
   - Case-insensitive matching (lowercased)

3. **Stat Extraction**: Direct values from CSV
   - No computed or derived values
   - No rounding or adjustments
   - Direct dictionary/object access

### No External Dependencies

- All data sources are local files
- No API calls or network requests
- No external service dependencies
- No randomization or stochastic processes

### Full Traceability

- All displayed stats are directly sourced from CSV
- Image file names are deterministically derived from Pokemon names
- Dataset statistics are computed from the same CSV
- No data transformations that lose traceability

## Testing Reproducibility

Run the reproducibility validation script:

```bash
python specs/001-pokedex-dashboard/validate_reproducibility.py
```

This script tests:
1. Data loading consistency across multiple loads
2. Stats match exactly to source CSV
3. Image lookup functions correctly
4. Validation utilities work properly
5. Data structures correctly represent source data

## Data Quality Issues

### Known Limitations

1. **Missing Images**: Some Pokemon may not have image files
   - Expected coverage: ~80-90% of dataset
   - Missing images display fallback message

2. **Type 2 Optional**: Some Pokemon have only one type
   - Type 2 column contains NaN/empty values
   - Handled gracefully in dashboard

3. **Stat Ranges**: Stats vary by Pokemon
   - HP range: typically 20-250
   - Other stats range: typically 5-180
   - Total range: typically 150-720

### Data Integrity

- No null values in critical columns
- No negative stat values
- All Pokemon have unique names
- Generation values are valid (1-7)

## Performance Considerations

### Caching

- CSV DataFrame cached in memory after first load
- Loaded images cached to prevent repeated disk access
- Memory usage: ~5-10 MB for typical dataset

### Optimization Opportunities

- Pre-render images at app startup
- Pre-compute exploratory chart data
- Implement pagination for large datasets

## Pipeline Dependencies

1. Python 3.10+
2. pandas: Data loading and manipulation
3. pillow: Image processing
4. All data files must exist at expected paths:
   - `data/Pokemon.csv`
   - `data/images/`

## Assumptions for Reproducibility

1. **File Locations**: Files remain at fixed paths
2. **CSV Structure**: Column names and count remain unchanged
3. **Data Values**: Source CSV values don't change
4. **Image Files**: Available images remain available
5. **Python Version**: Python 3.10+ behavior is consistent
6. **Dependencies**: pandas, pillow versions have compatible behavior
