def site_chrome(request):
    return {
        "site_name": "FloodWatch",
        "nav_items": [
            ("overview", "Overview"),
            ("assess", "Assess a place"),
            ("events", "Flood events"),
            ("model", "Model results"),
        ],
    }
