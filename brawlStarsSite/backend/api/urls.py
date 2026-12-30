from django.urls import path
from . import views

urlpatterns = [
    path("statistic/<str:tag>/", views.UserBrawl.as_view()),
]