import numpy as np
import pytest
import xarray as xr
from src.analysis_tools import (load_sst, monthly_climatology,
                                calculate_anomalies, monthly_variability)


@pytest.fixture
def sample():
    return xr.DataArray([[10., 20.], [12., 24.], [14., 28.]],
                        dims=("year", "month"),
                        coords={"year": [2000, 2001, 2002], "month": [1, 2]})


def test_real_data_shape_and_coverage():
    sst = load_sst()
    assert sst.shape == (61, 12)
    assert sst.year.values.tolist() == list(range(1950, 2011))
    assert np.isfinite(sst.values).all()


def test_climatology_normal(sample):
    np.testing.assert_allclose(monthly_climatology(sample, 2000, 2001), [11, 22])


def test_invalid_baseline(sample):
    with pytest.raises(ValueError):
        monthly_climatology(sample, 2002, 2000)


def test_baseline_outside_record(sample):
    with pytest.raises(ValueError):
        monthly_climatology(sample, 1999, 2001)


def test_vectorized_anomalies(sample):
    mean = monthly_climatology(sample, 2000, 2002)
    anomalies = calculate_anomalies(sample, mean)
    assert anomalies.dims == ("year", "month")
    np.testing.assert_allclose(anomalies, [[-2, -4], [0, 0], [2, 4]])


def test_month_mismatch(sample):
    mean = monthly_climatology(sample, 2000, 2002).assign_coords(month=[2, 3])
    with pytest.raises(ValueError):
        calculate_anomalies(sample, mean)


def test_sample_standard_deviation(sample):
    anomalies = calculate_anomalies(sample, monthly_climatology(sample, 2000, 2002))
    np.testing.assert_allclose(monthly_variability(anomalies), [2, 4])


def test_insufficient_years(sample):
    with pytest.raises(ValueError):
        monthly_variability(sample.isel(year=[0]))
