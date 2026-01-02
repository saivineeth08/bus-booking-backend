from rest_framework import serializers
from .models import Route
from bookings.models import Booking


class RouteSearchSerializer(serializers.ModelSerializer):
    bus_number = serializers.CharField(source='bus.bus_number', read_only=True)
    bus_type = serializers.CharField(source='bus.bus_type', read_only=True)
    total_seats = serializers.IntegerField(source='bus.total_seats', read_only=True)
    available_seats = serializers.SerializerMethodField()

    class Meta:
        model = Route
        fields = [
            'id',
            'source',
            'destination',
            'date',
            'departure_time',
            'arrival_time',
            'fare',
            'bus_number',
            'bus_type',
            'total_seats',
            'available_seats',
        ]

    def get_available_seats(self, route):
        booked = Booking.objects.filter(
            route=route,
            is_cancelled=False
        ).aggregate(models.Sum('seats_booked'))['seats_booked__sum'] or 0

        return route.bus.total_seats - booked
