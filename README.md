# Climate and Soil Data Downloader (NASA POWER)

## Overview

This Python script automatically downloads **daily climate and soil variables** from the **NASA POWER database** for multiple locations and calculates **reference evapotranspiration (ET₀)** using the **Samani method**.

The script reads coordinates from an Excel file and exports a complete climate–soil dataset for each location into separate Excel reports.

The tool is useful for:

* Hydrology studies
* Agro-climatic analysis
* Soil water balance modeling
* Environmental and climate research

---

## Features

* Download **daily climate data**
* Download **soil moisture and soil temperature**
* Automatic **ET₀ calculation (Samani method)**
* Batch processing for **multiple locations**
* Automatic **Excel report generation**
* Clean and structured outputs

---

## Climate Variables Downloaded

| Variable         | Description             | Unit   |
| ---------------- | ----------------------- | ------ |
| Temp_Max_C       | Maximum air temperature | °C     |
| Temp_Min_C       | Minimum air temperature | °C     |
| Temp_Avg_C       | Mean air temperature    | °C     |
| Precip_mm        | Precipitation           | mm/day |
| Wind_Speed_2m_ms | Wind speed at 2 m       | m/s    |
| Humidity_pct     | Relative humidity       | %      |

---

## Soil Variables Downloaded

| Variable              | Description                 |
| --------------------- | --------------------------- |
| Soil_Temp_Surface_C   | Surface soil temperature    |
| Soil_Moisture_0-5cm   | Soil moisture (0–5 cm)      |
| Soil_Moisture_0-100cm | Root zone soil moisture     |
| Soil_Moisture_Profile | Total soil moisture profile |

---

## Calculated Variable

### Reference Evapotranspiration (ET₀)

The script calculates **ET₀ using the Samani equation**:

ET₀ = 0.0023 × Ra × (Tavg + 17.8) × √(Tmax − Tmin)

Where:

* **Ra** = extraterrestrial radiation
* **Tavg** = average temperature
* **Tmax / Tmin** = daily maximum and minimum temperatures

---

## Input File

The script requires an Excel file named:

```
locations.xlsx
```

Example structure:

| location_name | latitude | longitude |
| ------------- | -------- | --------- |
| Tunis         | 36.80    | 10.18     |
| Sfax          | 34.74    | 10.76     |
| Tozeur        | 33.92    | 8.13      |

---

## Output

A folder named:

```
Climate_Soil_Results
```

will be created automatically.

For each location the script generates:

```
LocationName_Full_Report.xlsx
```

Example:

```
Tunis_Full_Report.xlsx
Sfax_Full_Report.xlsx
Tozeur_Full_Report.xlsx
```

Each file contains **daily time series data**.

---

## Study Period

Default period:

```
2002-01-01 → 2022-12-31
```

You can modify it in the script:

```python
START_DATE = "20020101"
END_DATE = "20221231"
```

---

## Requirements

Python libraries required:

```
pandas
numpy
requests
openpyxl
```

Install them using:

```
pip install pandas numpy requests openpyxl
```

---

## How to Run

1. Place files in the same folder:

```
Clim+Soil.py
locations.xlsx
```

2. Run the script:

```
python Clim+Soil.py
```

3. Results will appear in:

```
Climate_Soil_Results/
```

---

## Data Source

Data are obtained from the **NASA POWER API**:

https://power.larc.nasa.gov/

NASA POWER provides global meteorological and solar data suitable for **agriculture, hydrology, and environmental studies**.

---
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18989071.svg)](https://doi.org/10.5281/zenodo.18989071)
