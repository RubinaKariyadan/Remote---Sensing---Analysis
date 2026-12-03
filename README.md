# Remote Sensing & Hydroclimatic Data Analysis

**Exploratory Data Analysis | Python | Remote Sensing | Environmental Data | Streamlit**

## Project Overview

This project explores the relationships between hydroclimatic conditions and vegetation variability across the Sacramento and San Joaquin River basins in California, USA.

Using 13 years of monthly environmental data (October 2002 – September 2015), the project investigates how precipitation, temperature, evapotranspiration, water storage and vegetation indicators vary over time.

The project combines exploratory data analysis, statistical analysis and interactive visualization through a Streamlit dashboard.

## Project Objectives

- Explore temporal patterns in hydroclimatic and vegetation variables.
- Investigate relationships between water availability and vegetation indicators.
- Identify correlations and potential environmental patterns.
- Build an interactive dashboard to make the findings accessible.

## Dataset

| Attribute | Description |
|---|---|
| Study region | Sacramento and San Joaquin River basins, California |
| Time period | October 2002 – September 2015 |
| Frequency | Monthly |
| Observations | 156 |
| Environmental variables | 10 |

### Variables analysed

- Precipitation
- Streamflow / discharge
- Mean temperature
- Vapor pressure deficit (VPD)
- Evapotranspiration (ET)
- Total Water Storage Anomaly (TWSA)
- Rate of change in TWSA
- Normalized Difference Vegetation Index (NDVI)
- Leaf Area Index (LAI)
- Rate of change in LAI

**Important:** The environmental measurements are expressed as anomalies. They represent deviations from a reference-period average, rather than absolute environmental measurements.

## Tools & Technologies

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- Jupyter Notebook
- Streamlit
- Git and GitHub

## Exploratory Data Analysis

The following analyses were performed:

- Data cleaning and preprocessing
- Descriptive statistics
- Distribution analysis and histograms
- Time-series analysis
- Monthly seasonal pattern analysis
- Correlation analysis
- Scatterplots and regression visualizations
- Boxplots and outlier exploration
- Bar and pie chart visualizations

## Key Findings

The exploratory analysis identified several relationships:

| Variable relationship | Pearson correlation |
|---|---:|
| TWSA vs NDVI | +0.57 |
| Evapotranspiration vs TWSA | +0.34 |
| VPD vs NDVI | -0.26 |
| Precipitation vs NDVI | +0.22 |

These results suggest that vegetation greenness (NDVI) has a moderate positive association with total water storage anomalies in this dataset.

The negative association between VPD and NDVI suggests that higher atmospheric moisture demand may coincide with lower vegetation greenness.

**Interpretation caution:** Correlation does not establish causation. These are exploratory relationships, not proof of environmental mechanisms.

## Interactive Streamlit Dashboard

The project includes an interactive dashboard with:

- Dataset overview and summary metrics
- Interactive variable selection
- Distribution analysis
- Time-series visualization
- Correlation heatmap
- Scatterplot analysis
- Monthly pattern analysis
- Average anomaly comparisons
- NDVI category distribution
- Dataset explorer and CSV download

## How to Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/RubinaKariyadan/Remote---Sensing---Analysis.git
```

### 2. Navigate to the project folder

```bash
cd Remote---Sensing---Analysis
```

### 3. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Launch the Streamlit dashboard

```bash
streamlit run app.py
```

The dashboard should open in your browser at:

`http://localhost:8501`

## Project Structure

```text
Remote-Sensing-Analysis/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   └── Dataset-1.csv
│
├── notebooks/
│   └── EDA_Remote_Sensing.ipynb
│
└── src/
    ├── data_cleaning.py
    ├── data_analysis.py
    └── data_visualization.py
```

## Limitations

- The dataset covers a historical period (2002–2015), not current environmental conditions.
- Regional averages can hide local differences in vegetation and water availability.
- Correlations alone cannot establish causal relationships.
- Lagged relationships, autocorrelation and more advanced predictive modelling require further investigation.
- The findings should be interpreted within the geographical and temporal scope of the dataset.

## Data Source & Research Reference

The dataset is associated with the following peer-reviewed research:

Ukasha, M., Ramirez, J. A., & Niemann, J. D. (2022). *Temporal Variations of NDVI and LAI and Interactions With Hydroclimatic Variables in a Large and Agro-Ecologically Diverse Region.*

Journal of Geophysical Research: Biogeosciences, 127.

https://doi.org/10.1029/2021JG006395

Original research data repository:

https://doi.org/10.25675/10217/233661

Please refer to the original dataset repository and its terms for data redistribution and reuse.

## Project Status

- [x] Data cleaning and preprocessing
- [x] Exploratory data analysis
- [x] Statistical analysis and visualizations
- [x] Interactive Streamlit dashboard
- [x] GitHub repository publication

## Author

**Rubina Kariyadan**

Data Analytics | Data Science | Machine Learning | Remote Sensing

GitHub: https://github.com/RubinaKariyadan
## Live Dashboard

Explore the interactive dashboard:
[Open Remote Sensing EDA Dashboard](https://remote---sensing---analysis-hyiwhx2d3zqmrr2ozwg7vr.streamlit.app/)

## Deployment

The dashboard is deployed using Streamlit Community Cloud.