# Deployment & Usage Instructions

## Local Development Setup

### Prerequisites

- Python 3.10 or higher
- Virtual environment (recommended)
- Git (for version control)

### Step 1: Clone/Setup Project

```bash
cd c:\Users\Estácio\pokedex_data_analysis
```

### Step 2: Create Virtual Environment

Using `uv`:
```bash
uv venv --python 3.10 venv
```

Or using `venv`:
```bash
python -m venv venv
```

### Step 3: Install Dependencies

Using `uv`:
```bash
uv pip install --python venv\Scripts\python.exe -r specs\001-pokedex-dashboard\requirements.txt
```

Or using `pip`:
```bash
venv\Scripts\pip install -r specs\001-pokedex-dashboard\requirements.txt
```

### Step 4: Verify Data Assets

Ensure the following files exist:
- `data/Pokemon.csv` - Dataset with 800 Pokemon
- `data/images/` - Directory with Pokemon image files

```bash
dir data\Pokemon.csv
dir data\images\
```

### Step 5: Run the Dashboard

```bash
cd specs\001-pokedex-dashboard
streamlit run streamlit_app.py
```

The dashboard will open in your default browser at `http://localhost:8501`

## Usage

### Pokemon Viewer Tab

1. **Select Pokemon**: Use the dropdown to choose any of the 800 Pokemon
2. **View Details**:
   - Pokemon image (if available)
   - Type(s) information
   - Main stats: HP, Attack, Defense, Speed, Total
   - Generation and Legendary status
3. **Extended View**: Click "Extended Stats" to see:
   - All 6 stats including Sp. Atk and Sp. Def
   - Comparison to dataset averages

### Dataset Explorer Tab

1. **Key Metrics**: View summary statistics
   - Total Pokemon count
   - Number of generations
   - Legendary Pokemon count
   - Average Total stat

2. **Charts**:
   - Stat Distribution: Histogram of HP, Attack, Defense, Speed
   - Generation Coverage: Bar chart of Pokemon per generation
   - Type Distribution: Horizontal bar chart of primary types

3. **Data Filter**: Filter the full dataset by:
   - Generation (1-7)
   - Type 1 (primary type)
   - View filtered results in table format

## Validation & Testing

### Run Reproducibility Tests

Verify the entire pipeline is reproducible:

```bash
cd specs\001-pokedex-dashboard
python -m venv\Scripts\python.exe validate_reproducibility.py
```

Expected output:
```
==================================================
POKEMON DASHBOARD - REPRODUCIBILITY VALIDATION
==================================================

Test 1: Data Loading Consistency
✓ Shape consistent: (800, 13)
✓ Data identical across two loads
✓ Individual Pokemon data consistent

... (more tests) ...

VALIDATION SUMMARY
==================================================
✓ Passed: 5/5
✗ Failed: 0/5

✨ All reproducibility tests passed! ✨
```

### Manual Testing Checklist

- [ ] Dashboard starts without errors
- [ ] Pokemon dropdown displays all 800 Pokemon
- [ ] Selecting a Pokemon displays correct image
- [ ] Stats match the CSV values exactly
- [ ] Charts render without errors
- [ ] Type 1 and Type 2 display correctly
- [ ] Missing images show fallback message
- [ ] Generation and Legendary indicators show correct values
- [ ] Dataset filter works for Generation and Type
- [ ] Extended stats show all 6 main stats

## Troubleshooting

### "data/Pokemon.csv not found"

**Issue**: Dataset file is missing or in wrong location

**Solution**:
1. Verify file exists: `dir data\Pokemon.csv`
2. Check file is readable
3. Ensure no typos in file path

### "No module named 'streamlit'"

**Issue**: Dependencies not installed

**Solution**:
```bash
uv pip install --python venv\Scripts\python.exe -r specs\001-pokedex-dashboard\requirements.txt
```

### Images not displaying

**Issue**: Image directory missing or files not found

**Solution**:
1. Verify directory exists: `dir data\images\`
2. Check image files are in correct format (PNG, JPG, GIF)
3. Run validation script to check image coverage:
   ```bash
   python validate_reproducibility.py
   ```
4. Dashboard will still work with fallback messages if some images missing

### Streamlit not recognizing changes

**Issue**: Streamlit caching old files

**Solution**:
1. Clear Streamlit cache:
   ```bash
   streamlit cache clear
   ```
2. Restart the Streamlit server
3. Hard refresh browser (Ctrl+F5)

## Performance Considerations

### Memory Usage

- Dataset loaded once on startup: ~5-10 MB
- Images cached in memory: ~50-100 MB (depending on image count)
- Typical total memory usage: 100-150 MB

### Optimization Tips

- **Large Image Sets**: Consider lazy-loading images if >5000 Pokemon
- **Frequent Access**: Current caching strategy is optimal for <1000 Pokemon
- **Multiple Users**: Streamlit apps run per-user session (no shared state)

### Browser Recommendations

- Chrome/Edge: Best performance
- Firefox: Good performance
- Safari: Good performance
- Older browsers: May experience slowdowns with large charts

## Deployment Scenarios

### Single-User Local Deployment

Use this guide above - run `streamlit run streamlit_app.py` on local machine

### Team/Lab Deployment

For sharing with a team on a network:

1. **On Server Machine**:
   ```bash
   streamlit run streamlit_app.py --server.address 0.0.0.0 --server.port 8501
   ```

2. **On Client Machines**:
   - Open browser to: `http://<server-ip>:8501`
   - Replace `<server-ip>` with server machine's IP address

**Note**: Each user gets their own session. Data is shared but selections are per-user.

### Cloud Deployment (Streamlit Cloud)

1. Push code to GitHub repository
2. Go to https://streamlit.io/cloud
3. Connect your GitHub repo
4. Select branch and file (`streamlit_app.py`)
5. Deploy button will build and launch app

**Limitations**:
- Limited storage for images (upload to GitHub or cloud storage)
- Resource limits on free tier
- Public access (unless authenticated)

## Data Pipeline Validation

Before deploying, validate your data:

```bash
python validate_reproducibility.py
```

This confirms:
- CSV loads consistently
- Stats match source data
- Images can be found and loaded
- All validation checks pass

## Support & Troubleshooting

### Common Issues

| Issue | Solution |
|-------|----------|
| App won't start | Verify Python 3.10+, all dependencies installed |
| CSV not found | Verify `data/Pokemon.csv` exists |
| Images not showing | Check `data/images/` has Pokemon images |
| Charts blank | Refresh browser, check console for errors |
| Slow performance | Close other applications, increase browser cache |

### Debug Mode

To run with debug output:

```bash
streamlit run streamlit_app.py --logger.level=debug
```

### Logs

Streamlit logs are displayed in terminal where you run the command.

## Uninstall/Cleanup

To remove the Streamlit installation:

```bash
# Remove virtual environment
rmdir /s /q venv

# Or, if using different approach
deactivate
python -m venv --remove-env venv
```

## Next Steps

- Customize colors and styling by editing `streamlit_app.py`
- Add more analysis charts by extending `exploration.py`
- Integrate with other data sources by extending `data_loader.py`
- Deploy to Streamlit Cloud for public access
