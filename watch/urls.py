from django.urls import path

from . import views

urlpatterns = [
    path("", views.overview, name="overview"),
    path("assess/", views.assess, name="assess"),
    path("events/", views.events, name="events"),
    path("model/", views.model_results, name="model"),
    path("figures/<str:name>", views.figure, name="figure"),
]
