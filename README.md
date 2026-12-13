# Seasonal variability of sea surface temperature in the eastern tropical Pacific

EAPS 507 final project

## Question
Which calendar months show the largest year-to-year variability in monthly mean sea surface temperature (SST) in the Niño 1+2 region from 1950 through 2010? Seasonal differences matter because the size of a typical ocean temperature departure depends on the time of year; the eastern tropical Pacific is also an important region for studying El Niño and La Niña.

## Data
NOAA ERSST v3b historical Niño 1+2 regional monthly means, bundled in statsmodels. The region is 0–10°S, 90–80°W. There are 61 years × 12 months = 732 values in °C. See [data access](data/README.md) for the source and version. No API key or external data file is necessary.

## Setup and run
Use Python 3.13 (tested with 3.13.5). From the repository root:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -v
python -m notebook
```

On Windows PowerShell, use `.venv\Scripts\Activate.ps1` instead of `source`. In Jupyter, open `notebooks/data_check.ipynb` first (optional preliminary check), then `notebooks/final_analysis.ipynb`. Select the environment's Python kernel and run all cells from the top. The final notebook recreates the three PNG figures and `figures/monthly_summary.csv`. Alternatively, after installing the requirements, execute the notebook with `jupyter nbconvert --to notebook --execute --inplace notebooks/final_analysis.ipynb`.

This project was successfully tested using Python 3.13.17 on macOS. All eight unit tests passed, and both notebooks executed successfully.

## Method
Reshape the historical table into a two-dimensional xarray DataArray, verify its coordinates and values, compute a calendar-month climatology over 1950–2010, subtract it from each year by coordinate-aware broadcasting, and compute the sample standard deviation across years for each month. The analysis is descriptive; no hypothesis test is performed. A 1981–2010 baseline comparison demonstrates that changing the baseline shifts anomalies but not the standard deviation across the same full record.

## Main result
May has the largest sample standard deviation (1.32 °C), while February has the smallest (0.80 °C). March is the warmest average month (26.25 °C) and September the coolest (20.58 °C). These are different quantities: the monthly mean describes the average seasonal cycle, and the standard deviation describes interannual variability. See the final notebook for details and limitations.

## Files
- `notebooks/`: preliminary and final analysis
- `src/analysis_tools.py`: four reusable functions
- `tests/`: automated normal, error, vectorized and real-data tests
- `figures/`: plots, captions and numerical summary
- `data/README.md`: data provenance

## Limitations
One region, monthly spatially averaged reconstructed data, historical period ending in 2010, no detrending or formal significance test. This cannot establish the cause of the seasonal variability or diagnose ENSO events by itself.
