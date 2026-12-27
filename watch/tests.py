from django.test import Client, SimpleTestCase


class FloodWatchPages(SimpleTestCase):
    def setUp(self):
        self.client = Client()

    def test_pages_load(self):
        for path in ("/", "/assess/", "/events/", "/model/"):
            response = self.client.get(path)
            self.assertEqual(response.status_code, 200, path)

    def test_example_prediction(self):
        response = self.client.post(
            "/assess/",
            {
                "latitude": "25.00797",
                "longitude": "91.31712",
                "rain_prev_1d_mm": "67.79",
                "rain_prev_3d_mm": "158.44",
                "rain_prev_7d_mm": "462.09",
                "elevation_m": "10",
                "historical_flood_count": "9",
                "observed_label": "Flooded",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Flooded")
        self.assertContains(response, "Random Forest")

    def test_rejects_rain_totals_out_of_order(self):
        response = self.client.post(
            "/assess/",
            {
                "latitude": "24.5",
                "longitude": "90.0",
                "rain_prev_1d_mm": "40",
                "rain_prev_3d_mm": "10",
                "rain_prev_7d_mm": "12",
                "elevation_m": "12",
                "historical_flood_count": "0",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "3-day total")

    def test_unknown_figure_is_not_served(self):
        response = self.client.get("/figures/../models/best_flood_model.pkl/")
        self.assertEqual(response.status_code, 404)
