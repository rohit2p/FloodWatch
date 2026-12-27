# FloodWatch

FloodWatch is a beginner-friendly data analysis and machine learning notebook. It studies mapped flood events in Bangladesh and asks whether rainfall, elevation, location, and earlier mapped floods can help identify places that were flooded.

This repository contains the notebook only. There is no website, API, or dashboard here.

## What the notebook does

The notebook `notebooks/FloodWatch_Analysis.ipynb`:

1. Loads public flood maps from the Global Flood Database.
2. Matches those maps to CHIRPS rainfall and SRTM elevation by location and date.
3. Builds a cleaned table of sampled locations.
4. Explores the data with charts.
5. Trains Logistic Regression, a Decision Tree, and a Random Forest.
6. Compares the models, with special attention to recall.
7. Saves the selected model for later use.

The study uses 20 rain-related flood events in Bangladesh from 2003 to 2017. Three mapped Bangladesh events were left out because their recorded causes were a dam or levee break, a tropical cyclone, or storm surge.

## Project layout

```text
FloodWatch/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   └── FloodWatch_Analysis.ipynb
├── models/
├── outputs/
│   ├── figures/
│   └── model_comparison.csv
├── README.md
└── requirements.txt
```

Large flood-map and elevation downloads are not stored in git. The notebook downloads them the first time it runs. A smaller processed table is saved in `data/processed/` after the matching step.

## Ubuntu setup

Run these commands in a terminal.

### 1. Check Python

```bash
python3 --version
```

This prints the installed Python version. FloodWatch needs Python 3.10 or newer.

### 2. Create a project folder and enter it

If you already have this repository, open a terminal in the `FloodWatch` folder. If you are starting from an empty folder:

```bash
mkdir -p ~/FloodWatch
cd ~/FloodWatch
```

`mkdir` creates the folder. `cd` moves the terminal into that folder. Later commands should be run from `FloodWatch`.

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

This creates a private Python environment in `.venv`, so project packages stay separate from the rest of Ubuntu.

### 4. Activate the environment

```bash
source .venv/bin/activate
```

After this, the terminal prompt usually starts with `(.venv)`. Install packages only while the environment is active.

### 5. Install the required packages

From the `FloodWatch` folder:

```bash
pip install -r requirements.txt
```

This installs Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Rasterio, Joblib, and Jupyter.

### 6. Start Jupyter Notebook

```bash
jupyter notebook
```

Jupyter starts a local notebook server and usually opens a browser page. If it does not, copy the URL printed in the terminal, often `http://localhost:8888`, into your browser.

### 7. Open the notebook

In the Jupyter file list, open `notebooks/FloodWatch_Analysis.ipynb`. Run the cells from top to bottom with Shift+Enter.

The first full run needs internet access. It downloads flood maps, elevation tiles, and Bangladesh rainfall windows. Later runs reuse files already saved in `data/raw/`.

## Data sources

- Global Flood Database: https://global-flood-database.cloudtostreet.ai/
- Event dates and causes: Global Flood Database quality-control table
- CHIRPS v3 daily rainfall: https://www.chc.ucsb.edu/data/chirps3
- SRTM elevation: public 1-arc-second elevation tiles

Flood maps and rainfall are separate products. The notebook matches them with event dates, latitude, and longitude.

## Saved model

After the notebook finishes, the selected model is stored in `models/best_flood_model.pkl`. The same file also stores the feature names, their order, and the scaler when the selected model needs scaled inputs. A later Django app can load that file with Joblib. This project does not include the Django app.

## Limits

The flood maps cover large events that satellites could map. A place marked not flooded was not observed as flooded in that event. It is not proof that the place never floods. Rainfall is measured on a coarser grid than the flood maps. In Bangladesh, river flow from upstream rain can also cause flooding, so local rainfall is only part of the story.
