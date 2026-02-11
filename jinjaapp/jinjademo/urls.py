from django.urls import path
from . import views
from .views import dashboard_page, jinja_dashboard

urlpatterns = [
    path("dashboard/", views.dashboard_page, name='dashboard_page'),
    path("jinja/", views.jinja_dashboard, name="jinja_dashboard"),
]
