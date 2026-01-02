from django.db import transaction
from django.db.models import Sum
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import Booking
from buses.models import Route


class CreateBookingView(APIView):
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request):
        route_id = request.data.get('route_id')
        seats_requested = int(request.data.get('seats'))

        try:
            route = Route.objects.select_for_update().get(id=route_id)
        except Route.DoesNotExist:
            return Response(
                {"error": "Invalid route"},
                status=status.HTTP_400_BAD_REQUEST
            )

        booked_seats = Booking.objects.filter(
            route=route,
            is_cancelled=False
        ).aggregate(Sum('seats_booked'))['seats_booked__sum'] or 0

        available_seats = route.bus.total_seats - booked_seats

        if seats_requested > available_seats:
            return Response(
                {"error": "Not enough seats available"},
                status=status.HTTP_400_BAD_REQUEST
            )

        booking = Booking.objects.create(
            user=request.user,
            route=route,
            seats_booked=seats_requested
        )

        return Response(
            {
                "message": "Booking successful",
                "booking_id": booking.id
            },
            status=status.HTTP_201_CREATED
        )
class CancelBookingView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, booking_id):
        try:
            booking = Booking.objects.get(
                id=booking_id,
                user=request.user,
                is_cancelled=False
            )
        except Booking.DoesNotExist:
            return Response(
                {"error": "Invalid booking"},
                status=status.HTTP_400_BAD_REQUEST
            )

        booking.is_cancelled = True
        booking.save()

        return Response({"message": "Booking cancelled"})

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Booking
from .serializers import BookingSerializer


class UserBookingHistoryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        bookings = Booking.objects.filter(user=request.user).order_by('-booked_at')
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data)

from users.permissions import IsAdminUserRole


class AdminBookingListView(APIView):
    permission_classes = [IsAdminUserRole]

    def get(self, request):
        bookings = Booking.objects.all().order_by('-booked_at')
        serializer = BookingSerializer(bookings, many=True)
        return Response(serializer.data)
