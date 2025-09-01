from django.urls import path
from . import views

urlpatterns = [
    path('actions/', views.action_list, name='action-list'),
    path('actions/<int:id>/', views.action_detail, name='action-detail'),
]
