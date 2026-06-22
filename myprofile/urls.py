from django.urls import path
from .views import (
    ProfileCreateView,
    ProfileDetailView,
    ProfileMyView,
    ProfileUpdateView,
    ProfileDeleteView,
)

urlpatterns = [
    path('create/', ProfileCreateView.as_view(), name='profile-create'),
    path('me/', ProfileMyView.as_view(), name='profile-me'),
    path('<int:pk>/', ProfileDetailView.as_view(), name='profile-detail'),
    path('<int:pk>/update/', ProfileUpdateView.as_view(), name='profile-update'),
    path('<int:pk>/delete/', ProfileDeleteView.as_view(), name='profile-delete'),
]