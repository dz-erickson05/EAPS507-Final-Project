# Data access

The project uses the NOAA National Weather Service ERSST v3b monthly Niño 1+2 sea surface temperature archive (1950–2010), bundled in `statsmodels==0.14.6` as `statsmodels.datasets.elnino`. This is a historical regional average, not a current operational index or a gridded field. The region spans 0–10°S, 90–80°W. Values are monthly mean SST in degrees Celsius, not precomputed anomalies. The package provides a 61-row table with YEAR and twelve month columns. `load_sst()` converts it to an xarray DataArray with year and month dimensions. No external download or credentials are needed once the requirements are installed. Do not substitute the current NOAA index, which uses a different reconstruction version.

- Archive documentation: https://www.statsmodels.org/stable/datasets/generated/elnino.html
- NOAA ERSST v3b metadata: https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc%3AC00833/html
- Regional context: https://www.noaa.gov/jetstream/tropical/enso
