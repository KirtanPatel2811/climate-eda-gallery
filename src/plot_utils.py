"""
plot_utils.py
=============
Reusable plotting helpers and theme configuration for the Climate EDA Gallery.
All notebooks import from here for consistent styling across the repo.

Color philosophy: Viridis-based palette throughout.
  - Perceptually uniform (equal visual steps between values)
  - Colorblind-friendly (works for deuteranopia, protanopia, tritanopia)
  - Prints well in greyscale
  - Looks distinctly scientific, not AI-default-blue
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


# ─────────────────────────────────────────────
# 1. GLOBAL THEME CONFIGURATION
# ─────────────────────────────────────────────

PALETTE = {
    # Viridis-extracted anchors (colorblind-safe)
    "primary": "#3B528B",  # viridis mid-blue-purple
    "secondary": "#21918C",  # viridis teal
    "accent": "#5EC962",  # viridis green
    "warm": "#FDE725",  # viridis yellow
    "cool": "#440154",  # viridis deep purple
    "highlight": "#F89540",  # plasma orange — for annotations/callouts
    "dark": "#1A1A2E",
    "light_bg": "#F8F8F8",
    "grid": "#E4E4E4",
}

# ── Colormap names used throughout all notebooks ──────────────────────────
SEQUENTIAL = "viridis"  # perceptually uniform, colorblind-safe
DIVERGING = "RdYlGn"  # intuitive for climate (cold → warm)
CATEGORICAL = "viridis"

# Discrete viridis-sampled colors for multi-line/bar/category plots
VIRIDIS_CAT = [
    "#440154",  # deep purple
    "#3B528B",  # blue-purple
    "#21918C",  # teal
    "#5EC962",  # green
    "#FDE725",  # yellow
    "#F89540",  # orange (plasma)
    "#CC4778",  # pink-magenta (plasma)
    "#7AD151",  # lime
]

FIGSIZE_SMALL = (8, 5)
FIGSIZE_MEDIUM = (12, 6)
FIGSIZE_LARGE = (16, 8)
FIGSIZE_SQUARE = (8, 8)

EXPORT_DPI = 150
EXPORT_FORMAT = "png"


def set_theme():
    """Apply the global matplotlib/seaborn theme for all static plots."""
    sns.set_theme(style="whitegrid", font="DejaVu Sans")
    plt.rcParams.update(
        {
            "axes.prop_cycle": plt.cycler(color=VIRIDIS_CAT),
            "figure.facecolor": "white",
            "axes.facecolor": "white",
            "axes.edgecolor": "#CCCCCC",
            "axes.labelcolor": PALETTE["dark"],
            "axes.titlesize": 14,
            "axes.labelsize": 12,
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "legend.fontsize": 10,
            "figure.titlesize": 16,
            "grid.color": PALETTE["grid"],
            "grid.linewidth": 0.8,
            "image.cmap": "viridis",
        }
    )


def plotly_theme():
    """Return a consistent Plotly layout dict using viridis discrete colors."""
    return dict(
        template="plotly_white",
        font=dict(family="Inter, sans-serif", size=12, color=PALETTE["dark"]),
        title_font=dict(size=16, color=PALETTE["dark"]),
        colorway=VIRIDIS_CAT,
        margin=dict(l=60, r=40, t=60, b=60),
        paper_bgcolor="white",
        plot_bgcolor="white",
    )


# ─────────────────────────────────────────────
# 2. SAVE HELPER
# ─────────────────────────────────────────────


def save_fig(fig, filename: str, subdir: str = "", tight=True):
    """
    Save a matplotlib figure to the plots/ directory.

    Parameters
    ----------
    fig      : matplotlib Figure
    filename : str   e.g. "temperature_histogram"
    subdir   : str   e.g. "univariate"
    tight    : bool  apply tight_layout before saving
    """
    base = os.path.join(os.path.dirname(os.path.dirname(__file__)), "plots", subdir)
    os.makedirs(base, exist_ok=True)
    path = os.path.join(base, f"{filename}.{EXPORT_FORMAT}")
    if tight:
        fig.tight_layout()
    fig.savefig(path, dpi=EXPORT_DPI, bbox_inches="tight")
    print(f"✅  Saved → {path}")


def save_plotly(fig, filename: str, subdir: str = ""):
    """Save a Plotly figure as PNG via kaleido."""
    base = os.path.join(os.path.dirname(os.path.dirname(__file__)), "plots", subdir)
    os.makedirs(base, exist_ok=True)
    path = os.path.join(base, f"{filename}.png")
    fig.write_image(path, scale=2)
    print(f"✅  Saved → {path}")


# ─────────────────────────────────────────────
# 3. DATA LOADING HELPERS
# ─────────────────────────────────────────────

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def load_global(parse_dates=True) -> pd.DataFrame:
    """Load GlobalTemperatures.csv."""
    df = pd.read_csv(
        os.path.join(DATA_DIR, "GlobalTemperatures.csv"),
        parse_dates=["dt"] if parse_dates else False,
    )
    df.rename(columns={"dt": "date"}, inplace=True)
    return df


def load_by_country(parse_dates=True) -> pd.DataFrame:
    """Load GlobalLandTemperaturesByCountry.csv."""
    df = pd.read_csv(
        os.path.join(DATA_DIR, "GlobalLandTemperaturesByCountry.csv"),
        parse_dates=["dt"] if parse_dates else False,
    )
    df.rename(
        columns={
            "dt": "date",
            "AverageTemperature": "avg_temp",
            "AverageTemperatureUncertainty": "uncertainty",
            "Country": "country",
        },
        inplace=True,
    )
    return df


def load_major_cities(parse_dates=True) -> pd.DataFrame:
    """Load GlobalLandTemperaturesByMajorCity.csv."""
    df = pd.read_csv(
        os.path.join(DATA_DIR, "GlobalLandTemperaturesByMajorCity.csv"),
        parse_dates=["dt"] if parse_dates else False,
    )
    df.rename(
        columns={
            "dt": "date",
            "AverageTemperature": "avg_temp",
            "AverageTemperatureUncertainty": "uncertainty",
            "City": "city",
            "Country": "country",
            "Latitude": "lat",
            "Longitude": "lon",
        },
        inplace=True,
    )

    def parse_coord(series, neg_suffix):
        """Convert e.g. '20.09S' → -20.09 and '20.09N' → 20.09"""
        s = series.str.strip()
        sign = np.where(s.str.endswith(neg_suffix), -1, 1)
        magnitude = s.str[:-1].astype(float)
        return sign * magnitude

    df["lat_num"] = parse_coord(df["lat"], "S")
    df["lon_num"] = parse_coord(df["lon"], "W")
    return df


def load_cities_sample(n=500_000, seed=42) -> pd.DataFrame:
    """Load a random sample of GlobalLandTemperaturesByCity.csv (large file)."""
    path = os.path.join(DATA_DIR, "GlobalLandTemperaturesByCity.csv")
    total = sum(1 for _ in open(path)) - 1
    skip = sorted(
        np.random.default_rng(seed).choice(total, total - n, replace=False) + 1
    )
    df = pd.read_csv(path, skiprows=skip, parse_dates=["dt"] if True else False)
    df.rename(
        columns={
            "dt": "date",
            "AverageTemperature": "avg_temp",
            "AverageTemperatureUncertainty": "uncertainty",
            "City": "city",
            "Country": "country",
            "Latitude": "lat",
            "Longitude": "lon",
        },
        inplace=True,
    )
    return df


# ─────────────────────────────────────────────
# 4. COMMON PLOT HELPERS
# ─────────────────────────────────────────────


def add_recession_bands(ax, periods: list):
    """Shade rectangular bands on a time-axis plot (e.g. cold periods)."""
    for start, end in periods:
        ax.axvspan(start, end, alpha=0.15, color="grey", zorder=0)


def annotate_max_min(ax, x, y, fmt="{:.2f}"):
    """Annotate the maximum and minimum points on a line plot."""
    idx_max = np.argmax(y)
    idx_min = np.argmin(y)
    for idx, label, color in [
        (idx_max, "max", PALETTE["highlight"]),
        (idx_min, "min", PALETTE["cool"]),
    ]:
        ax.annotate(
            fmt.format(y[idx]),
            xy=(x[idx], y[idx]),
            xytext=(10, 10),
            textcoords="offset points",
            fontsize=9,
            color=color,
            arrowprops=dict(arrowstyle="->", color=color),
        )


def rotating_xticks(ax, rotation=45, ha="right"):
    """Rotate x-axis tick labels."""
    ax.set_xticklabels(ax.get_xticklabels(), rotation=rotation, ha=ha)


def add_value_labels(ax, fmt="{:.1f}", fontsize=9, color=None):
    """Add value labels on top of bar charts."""
    if color is None:
        color = PALETTE["dark"]
    for patch in ax.patches:
        height = patch.get_height()
        ax.text(
            patch.get_x() + patch.get_width() / 2,
            height + 0.02 * abs(height),
            fmt.format(height),
            ha="center",
            va="bottom",
            fontsize=fontsize,
            color=color,
        )


def styled_title(ax, title: str, subtitle: str = ""):
    """Set a styled title with optional subtitle."""
    ax.set_title(title, fontsize=14, fontweight="bold", pad=12)
    if subtitle:
        ax.text(
            0.5,
            1.02,
            subtitle,
            transform=ax.transAxes,
            ha="center",
            fontsize=10,
            color="grey",
            style="italic",
        )


def viridis_colors(n: int) -> list:
    """Return n evenly-spaced colors sampled from the viridis colormap."""
    cmap = plt.get_cmap("viridis")
    return [cmap(i / max(n - 1, 1)) for i in range(n)]


# ─────────────────────────────────────────────
# 5. COLOUR SCALES
# ─────────────────────────────────────────────

# For choropleth / continuous temperature maps (Plotly)
TEMP_COLORSCALE = "viridis"

# For diverging anomaly maps (below/above baseline)
ANOMALY_COLORSCALE = [
    [0.0, "#2166AC"],  # cold anomaly — blue
    [0.25, "#92C5DE"],
    [0.5, "#F7F7F7"],  # neutral
    [0.75, "#F4A582"],
    [1.0, "#D6604D"],  # warm anomaly — red
]
