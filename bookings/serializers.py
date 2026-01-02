from rest_framework import serializers
from .models import Booking


class BookingSerializer(serializers.ModelSerializer):
    route_info = serializers.SerializerMethodField()

    class Meta:
        model = Booking
        fields = [
            'id',
            'seats_booked',
            'is_cancelled',
            'booked_at',
            'route_info',
        ]

    def get_route_info(self, booking):
        route = booking.route
        return {
            "source": route.source,
            "destination": route.destination,
            "date": route.date,
            "departure_time": route.departure_time,
            "arrival_time": route.arrival_time,
            "fare": route.fare,
            "bus_number": route.bus.bus_number,
        }
