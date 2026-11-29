
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('detection/', views.detection_page, name='detection'),
    path('results/<int:record_id>/', views.prediction_result, name='prediction_result'),
    path('disease-info/', views.disease_info, name='disease_info'),
    path('history/', views.detection_history, name='history'),
    path('about/', views.about, name='about'),
]
