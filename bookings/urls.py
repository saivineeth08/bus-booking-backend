from django.urls import path
from .views import CreateBookingView, CancelBookingView
from .views import UserBookingHistoryView, AdminBookingListView

urlpatterns = [
    path('create/', CreateBookingView.as_view()),
    path('cancel/<int:booking_id>/', CancelBookingView.as_view()),
    path('my/', UserBookingHistoryView.as_view()),
    path('all/', AdminBookingListView.as_view()),
]

