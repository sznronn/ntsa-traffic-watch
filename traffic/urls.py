from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('incident/<int:incident_id>/', views.incident_detail, name='incident_detail'),
    path('report/', views.report_incident, name='report_incident'),
]