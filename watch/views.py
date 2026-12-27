from pathlib import Path

from django.conf import settings
from django.http import FileResponse, Http404
from django.shortcuts import render
from django.views.decorators.http import require_http_methods

from .forms import AssessmentForm
from .services import (
    example_observations,
    load_comparison,
    load_events,
    overview_stats,
    predict_flood,
)

ALLOWED_FIGURES = {
    "rainfall_distribution.png",
    "rainfall_by_event.png",
    "flood_event_frequency.png",
    "flood_label_counts.png",
    "rainfall_vs_flood.png",
    "elevation_vs_flood.png",
    "correlation_heatmap.png",
    "event_4508_sample_map.png",
    "confusion_matrices.png",
    "model_comparison.png",
    "random_forest_importance.png",
}


def overview(request):
    try:
        stats = overview_stats()
        error = None
    except Exception as exc:
        stats = None
        error = str(exc)
    return render(request, "watch/overview.html", {"stats": stats, "error": error})


@require_http_methods(["GET", "POST"])
def assess(request):
    examples = example_observations()
    result = None
    observed = None
    form = AssessmentForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        try:
            result = predict_flood(form.cleaned_data)
        except Exception as exc:
            form.add_error(None, f"The model could not score this place. {exc}")
        else:
            observed = request.POST.get("observed_label") or None

    return render(
        request,
        "watch/assess.html",
        {
            "form": form,
            "examples": examples,
            "result": result,
            "observed": observed,
        },
    )


def events(request):
    records = []
    for event in load_events().to_dict(orient="records"):
        event["is_test"] = event["Began"].year >= 2014
        records.append(event)
    return render(request, "watch/events.html", {"events": records})


def model_results(request):
    comparison = load_comparison().to_dict(orient="records")
    package_error = None
    try:
        from .services import load_model_package

        package = load_model_package()
        model_name = package["model_name"]
        features = package["feature_names"]
        importances = []
        raw_importance = getattr(package["model"], "feature_importances_", None)
        if raw_importance is not None:
            importances = [
                {
                    "name": name,
                    "value": round(float(value), 3),
                    "percent": round(float(value) * 100, 1),
                }
                for name, value in zip(features, raw_importance)
            ]
    except Exception as exc:
        model_name = None
        features = []
        importances = []
        package_error = str(exc)

    figures = [
        ("model_comparison.png", "Scores on flood events from 2014 onward"),
        ("confusion_matrices.png", "Where each model was right or wrong"),
        ("random_forest_importance.png", "Which features the Random Forest used most"),
        ("rainfall_vs_flood.png", "Rainfall before flooded and non-flooded places"),
        ("correlation_heatmap.png", "How the features relate to the flood label"),
    ]
    return render(
        request,
        "watch/model.html",
        {
            "comparison": comparison,
            "model_name": model_name,
            "features": features,
            "importances": importances,
            "package_error": package_error,
            "figures": figures,
        },
    )


def figure(request, name):
    if name not in ALLOWED_FIGURES:
        raise Http404("Figure not found")
    path = Path(settings.FIGURES_DIR) / name
    if not path.exists():
        raise Http404("Figure not found")
    return FileResponse(path.open("rb"), content_type="image/png")
