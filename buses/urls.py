from django.urls import path
from .views import RouteSearchView

urlpatterns = [
    path('search/', RouteSearchView.as_view(), name='route-search'),
]
