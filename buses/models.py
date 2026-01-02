from django.db import models


class Bus(models.Model):
    BUS_TYPE_CHOICES = (
        ('AC', 'AC'),
        ('NON_AC', 'Non AC'),
        ('SLEEPER', 'Sleeper'),
    )

    bus_number = models.CharField(max_length=20, unique=True)
    bus_type = models.CharField(max_length=10, choices=BUS_TYPE_CHOICES)
    total_seats = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.bus_number

class Route(models.Model):
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    date = models.DateField()
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    fare = models.DecimalField(max_digits=8, decimal_places=2)

    bus = models.ForeignKey(
        Bus,
        on_delete=models.CASCADE,
        related_name='routes'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('bus', 'date', 'departure_time')

    def __str__(self):
        return f"{self.source} → {self.destination} ({self.date})"
