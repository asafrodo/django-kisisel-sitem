# pages/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # URL rotalarımız buraya gelecek
    path('', views.home_page_view, name='home'),
    path('projects/', views.projects_page_view, name='projects'),
    path('cv/',views.cv_page_view, name='cv'),
    path('advice/',views.cv_page_view, name='advice'),
    path('project/<int:pk>/', views.project_detail_view, name='project_detail'),
]