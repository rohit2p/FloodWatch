"""Load the saved model and the real project tables."""

from functools import lru_cache

import joblib
import pandas as pd
from django.conf import settings


FEATURE_LABELS = {
    "latitude": "Latitude",
    "longitude": "Longitude",
    "rain_prev_1d_mm": "Previous-day rain",
    "rain_prev_3d_mm": "Previous 3-day rain",
    "rain_prev_7d_mm": "Previous 7-day rain",
    "elevation_m": "Elevation",
    "historical_flood_count": "Earlier mapped floods",
}


@lru_cache(maxsize=1)
def load_model_package():
    if not settings.MODEL_PATH.exists():
        raise FileNotFoundError(f"Saved model not found at {settings.MODEL_PATH}")
    return joblib.load(settings.MODEL_PATH)


@lru_cache(maxsize=1)
def load_events():
    events = pd.read_csv(settings.EVENTS_PATH)
    events["Began"] = pd.to_datetime(events["Began"])
    events["Ended"] = pd.to_datetime(events["Ended"])
    events["duration_days"] = (events["Ended"] - events["Began"]).dt.days + 1
    return events


@lru_cache(maxsize=1)
def load_sample():
    return pd.read_csv(settings.SAMPLE_PATH)


@lru_cache(maxsize=1)
def load_comparison():
    return pd.read_csv(settings.COMPARISON_PATH)


def example_observations():
    """Two real rows from the August 2017 event, used as form examples."""
    sample = load_sample()
    event = sample[sample["event_id"] == 4508]
    wet = event[event["flooded"] == 1].iloc[0]
    dry = event[event["flooded"] == 0].iloc[10]
    return [
        _example_from_row("flooded", "A flooded place from August 2017", wet),
        _example_from_row("dry", "A place not observed flooded in August 2017", dry),
    ]


def _example_from_row(key, title, row):
    return {
        "key": key,
        "title": title,
        "event_id": int(row["event_id"]),
        "event_start": row["event_start"],
        "observed": "Flooded" if int(row["flooded"]) == 1 else "Not flooded",
        "values": {
            "latitude": round(float(row["latitude"]), 5),
            "longitude": round(float(row["longitude"]), 5),
            "rain_prev_1d_mm": round(float(row["rain_prev_1d_mm"]), 2),
            "rain_prev_3d_mm": round(float(row["rain_prev_3d_mm"]), 2),
            "rain_prev_7d_mm": round(float(row["rain_prev_7d_mm"]), 2),
            "elevation_m": round(float(row["elevation_m"]), 1),
            "historical_flood_count": int(row["historical_flood_count"]),
        },
    }


def predict_flood(values):
    package = load_model_package()
    feature_names = package["feature_names"]
    row = pd.DataFrame([[values[name] for name in feature_names]], columns=feature_names)
    model_input = row
    if package.get("scaler") is not None:
        model_input = package["scaler"].transform(row)

    model = package["model"]
    predicted = int(model.predict(model_input)[0])
    probability = float(model.predict_proba(model_input)[0][1])
    return {
        "model_name": package["model_name"],
        "predicted": predicted,
        "predicted_label": "Flooded" if predicted == 1 else "Not flooded",
        "probability": probability,
        "probability_pct": round(probability * 100, 1),
    }


def overview_stats():
    sample = load_sample()
    events = load_events()
    comparison = load_comparison()
    forest = comparison[comparison["model"] == "Random Forest"].iloc[0]
    return {
        "event_count": int(len(events)),
        "sample_rows": int(len(sample)),
        "flood_share": round(float(sample["flooded"].mean()) * 100, 1),
        "median_rain_flooded": round(float(sample.loc[sample["flooded"] == 1, "rain_prev_7d_mm"].median()), 1),
        "median_rain_dry": round(float(sample.loc[sample["flooded"] == 0, "rain_prev_7d_mm"].median()), 1),
        "median_elev_flooded": round(float(sample.loc[sample["flooded"] == 1, "elevation_m"].median()), 1),
        "median_elev_dry": round(float(sample.loc[sample["flooded"] == 0, "elevation_m"].median()), 1),
        "forest_recall": round(float(forest["recall"]), 3),
        "forest_precision": round(float(forest["precision"]), 3),
        "forest_f1": round(float(forest["f1"]), 3),
    }
