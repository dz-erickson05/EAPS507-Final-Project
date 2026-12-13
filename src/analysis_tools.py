"""Functions for analyzing monthly eastern Pacific sea surface temperatures."""
import calendar
import numpy as np
import xarray as xr
from statsmodels.datasets import elnino

MONTH_NAMES = [calendar.month_abbr[m] for m in range(1, 13)]


def load_sst():
    """Return the NOAA monthly SST archive as a year-by-month DataArray (°C)."""
    frame = elnino.load_pandas().data
    columns = [name.upper() for name in MONTH_NAMES]
    return xr.DataArray(
        frame[columns].to_numpy(dtype=float),
        dims=("year", "month"),
        coords={"year": frame["YEAR"].astype(int).to_numpy(),
                "month": np.arange(1, 13)},
        name="sst",
        attrs={"units": "degC", "region": "Nino 1+2 (0–10 S, 90–80 W)",
               "source": "NOAA ERSST v3b, via statsmodels"},
    )


def monthly_climatology(sst, start_year, end_year):
    """Calculate mean SST for each calendar month over an inclusive baseline."""
    if start_year > end_year:
        raise ValueError("Start year must not exceed end year.")
    if start_year < sst.year.min().item() or end_year > sst.year.max().item():
        raise ValueError("Baseline must be within the available years.")
    baseline = sst.sel(year=slice(start_year, end_year))
    if baseline.sizes["year"] != end_year - start_year + 1:
        raise ValueError("Baseline contains missing years.")
    return baseline.mean(dim="year", skipna=False).assign_attrs(units="degC")


def calculate_anomalies(sst, climatology):
    """Subtract the matching calendar-month mean from each SST observation."""
    if not np.array_equal(sst.month.values, climatology.month.values):
        raise ValueError("Month coordinates must match.")
    return (sst - climatology).rename("sst_anomaly").assign_attrs(units="degC")


def monthly_variability(anomalies):
    """Return the sample standard deviation across years for every month (°C)."""
    if anomalies.sizes["year"] < 2:
        raise ValueError("At least two years are required.")
    return anomalies.std(dim="year", ddof=1, skipna=False).rename(
        "monthly_std").assign_attrs(units="degC")
