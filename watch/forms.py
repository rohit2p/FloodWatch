from django import forms


class AssessmentForm(forms.Form):
    latitude = forms.FloatField(
        label="Latitude",
        min_value=20.5,
        max_value=26.7,
        widget=forms.NumberInput(attrs={"step": "0.00001", "placeholder": "24.59"}),
    )
    longitude = forms.FloatField(
        label="Longitude",
        min_value=88.0,
        max_value=92.7,
        widget=forms.NumberInput(attrs={"step": "0.00001", "placeholder": "90.01"}),
    )
    rain_prev_1d_mm = forms.FloatField(
        label="Rain on the previous day (mm)",
        min_value=0,
        max_value=1500,
        widget=forms.NumberInput(attrs={"step": "0.01", "placeholder": "22"}),
    )
    rain_prev_3d_mm = forms.FloatField(
        label="Rain in the previous 3 days (mm)",
        min_value=0,
        max_value=2000,
        widget=forms.NumberInput(attrs={"step": "0.01", "placeholder": "64"}),
    )
    rain_prev_7d_mm = forms.FloatField(
        label="Rain in the previous 7 days (mm)",
        min_value=0,
        max_value=3000,
        widget=forms.NumberInput(attrs={"step": "0.01", "placeholder": "119"}),
    )
    elevation_m = forms.FloatField(
        label="Elevation (m)",
        min_value=-10,
        max_value=2000,
        widget=forms.NumberInput(attrs={"step": "0.1", "placeholder": "10"}),
    )
    historical_flood_count = forms.IntegerField(
        label="Earlier mapped floods at this place",
        min_value=0,
        max_value=20,
        widget=forms.NumberInput(attrs={"placeholder": "0"}),
    )

    def clean(self):
        cleaned = super().clean()
        rain_1 = cleaned.get("rain_prev_1d_mm")
        rain_3 = cleaned.get("rain_prev_3d_mm")
        rain_7 = cleaned.get("rain_prev_7d_mm")
        if None not in (rain_1, rain_3, rain_7):
            if rain_3 < rain_1:
                self.add_error(
                    "rain_prev_3d_mm",
                    "The 3-day total should be at least as large as the previous day.",
                )
            if rain_7 < rain_3:
                self.add_error(
                    "rain_prev_7d_mm",
                    "The 7-day total should be at least as large as the 3-day total.",
                )
        return cleaned
