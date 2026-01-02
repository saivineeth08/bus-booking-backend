from django.contrib import admin
from .models import Bus, Route


@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ('bus_number', 'bus_type', 'total_seats')
    search_fields = ('bus_number',)


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ('source', 'destination', 'date', 'departure_time', 'bus')
    list_filter = ('source', 'destination', 'date')
