from django.db import models
from django.core.exceptions import ValidationError
import random


class Booking(models.Model):
    first_name = models.CharField(max_length=100)
    reservation_date = models.DateField()
    reservation_time = models.TimeField()
    reservation_slot = models.IntegerField(null=True, blank=True)

    class Meta:
        # Prevent duplicate bookings for the same date and time
        unique_together = ('reservation_date', 'reservation_time')

    def save(self, *args, **kwargs):
        # Generate a random slot number if not provided
        if not self.reservation_slot:
            self.reservation_slot = random.randint(10, 99)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.first_name} - {self.reservation_date} at {self.reservation_time}"