from django.db import models

from apps.cars.models import Car
from apps.users.models import BaseModel, CustomUser


class OrderStatus(models.TextChoices):
    PENDING = "pending", "Pending"
    CONFIRMED = "confirmed", "Confirmed"
    ACTIVE = "active", "Active"
    COMPLETED = "completed", "Completed"
    CANCELLED = "cancelled", "Cancelled"


class Order(BaseModel):
    """
    Represents a car rental booking / order.

    Fields:
    - user: FK → User (the renter)
    - car: FK → Car
    - start_date: date rental begins
    - end_date: date rental ends
    - total_price: auto-calculated Decimal (daily_rate × days)
    - status: choices (pending / confirmed / active / completed / cancelled)
    - pickup_location: text
    - dropoff_location: text
    - notes: optional text from user
    - created_at, updated_at: timestamps
    """

    @property
    def days(self):
        days = self.end_date - self.start_date
        return days.days

    @property
    def total_price(self):
        total_price = self.car.daily_rate * self.days
        return total_price

    user = models.ForeignKey(
        CustomUser,
        related_name="orders",
        on_delete=models.CASCADE,
        verbose_name="User"
    )
    car = models.ForeignKey(
        Car,
        related_name="orders",
        on_delete=models.CASCADE,
        verbose_name="Car"
    )
    start_date = models.DateTimeField(
        verbose_name="Start date"
    )
    end_date = models.DateTimeField(
        verbose_name="End date"
    )
    status = models.CharField(
        max_length=32,
        choices=OrderStatus.choices,
        verbose_name="Status"
    )
    pickup_location = models.CharField(
        max_length=255,
        verbose_name="Pickup location"
    )
    dropoff_location = models.CharField(
        max_length=255,
        verbose_name="Dropoff location"
    )

    notes = models.TextField(
        verbose_name="Notes",
        blank=True, null=True
    )
