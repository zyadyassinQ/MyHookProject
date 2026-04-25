# hooks/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('api/generate/', views.generate_hook_api, name='generate_hook'),
    path('api/history/', views.get_history_api, name='get_history'),
    path('api/history/<int:hook_id>/', views.delete_hook_api, name='delete_hook'),
    path('api/history/clear/', views.clear_history_api, name='clear_history'),
]