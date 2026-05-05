# 🌍 Climate EDA Gallery

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python"/>
  <img src="https://img.shields.io/badge/Jupyter-Notebooks-orange?style=for-the-badge&logo=jupyter"/>
  <img src="https://img.shields.io/badge/Dataset-NOAA%20%2F%20Berkeley%20Earth-green?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Plots-50%2B-purple?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/License-MIT-lightgrey?style=for-the-badge"/>
</p>

> A comprehensive, portfolio-grade Exploratory Data Analysis of Global Climate Change data —  
> covering **50+ plot types** across univariate, bivariate, multivariate, time series, geospatial, and advanced visualizations.

---

## 📦 Dataset

**Berkeley Earth Surface Temperature Dataset** (via Kaggle)  
~ 8.5 million rows | 1750 – 2015 | Global coverage

| File | Description |
|------|-------------|
| `GlobalTemperatures.csv` | Monthly global averages since 1750 |
| `GlobalLandTemperaturesByCountry.csv` | Country-level monthly temperatures |
| `GlobalLandTemperaturesByCity.csv` | 3448 cities worldwide |
| `GlobalLandTemperaturesByState.csv` | State-level data |
| `GlobalLandTemperaturesByMajorCity.csv` | 100 major cities deep-dive |

📥 **Download:** [Kaggle Dataset Link](https://www.kaggle.com/datasets/berkeleyearth/climate-change-earth-surface-temperature-data)  
Place all CSVs inside the `data/` directory.

---

## 🗂️ Repository Structure

```
climate-eda-gallery/
│
├── data/                            # Raw CSVs (download from Kaggle)
│   └── README.md
│
├── notebooks/
│   ├── 01_data_overview.ipynb       # Shape, dtypes, missing values, summary stats
│   ├── 02_univariate.ipynb          # Histograms, KDE, Box, Violin, ECDF
│   ├── 03_bivariate.ipynb           # Scatter, Hexbin, 2D-KDE, Correlation heatmap
│   ├── 04_multivariate.ipynb        # Pairplot, Parallel Coords, Radar, Clustermap
│   ├── 05_time_series.ipynb         # Trend, Rolling stats, Seasonal decomp, Lag plots
│   ├── 06_geospatial.ipynb          # Choropleth, Scatter-geo, Folium heatmaps
│   └── 07_advanced_plots.ipynb      # Ridge, Beeswarm, Sunburst, Sankey, Waffle
│
├── plots/                           # Exported high-res plots (PNG/SVG)
│   ├── univariate/
│   ├── bivariate/
│   ├── multivariate/
│   ├── timeseries/
│   ├── geospatial/
│   └── advanced/
│
├── src/
│   └── plot_utils.py                # Reusable plotting helpers & theme config
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📊 Plot Coverage

| Category | Plots |
|----------|-------|
| **Univariate** | Histogram, KDE, Box, Violin, ECDF, Strip, Rug |
| **Bivariate** | Scatter, Hexbin, 2D-KDE, Regression, Heatmap, Bubble |
| **Multivariate** | Pairplot, Parallel Coords, Radar/Spider, Clustermap, PCA biplot |
| **Time Series** | Line, Rolling Mean/Std, Seasonal Decomp, ACF/PACF, Lag Plot, Anomaly |
| **Geospatial** | Choropleth (Plotly), Scatter-Geo, Folium Heatmap, Animated Globe |
| **Advanced** | Ridge Plot, Beeswarm, Sunburst, Treemap, Sankey, Waffle, Streamgraph |

---

## 🚀 Getting Started

```bash
# 1. Clone the repo
git clone https://github.com/KirtanPatel2811/climate-eda-gallery.git
cd climate-eda-gallery

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download dataset
# Visit https://www.kaggle.com/datasets/berkeleyearth/climate-change-earth-surface-temperature-data
# Place CSVs in the data/ folder

# 4. Run notebooks in order
jupyter notebook notebooks/
```

---

## 🛠️ Tech Stack

| Library | Purpose |
|---------|---------|
| `pandas`, `numpy` | Data wrangling |
| `matplotlib`, `seaborn` | Static, publication-quality plots |
| `plotly` | Interactive visualizations |
| `folium` | Geospatial heatmaps |
| `geopandas` | Geo data handling |
| `statsmodels` | Time series decomposition |
| `scikit-learn` | PCA for multivariate analysis |

---

## 👤 Author

**Kirtan Santoki** — B.Tech CSE, CSPIT CHARUSAT  
Applied AI/ML Researcher  

---

## 📄 License

MIT License — free to use, fork, and build upon.
