from django.urls import path
from . import views

urlpatterns = [
    path('analyze/', views.AnalyzeTasksView.as_view(), name='analyze'),
    path('suggest/', views.SuggestTasksView.as_view(), name='suggest'),
]
