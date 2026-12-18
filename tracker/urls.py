from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.dashboard_view, name="dashboard"),
    path("add", views.add_job_view, name="add_job"),
    path('edit/<int:pk>/', views.update_job_view, name='update_job'),
    path('delete/<int:pk>/', views.delete_job_view, name='delete_job'),
]
