from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("api/increment/", views.increment_api, name="increment_api"),
]