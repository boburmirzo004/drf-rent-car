from django.db import models

from apps.users.models import BaseModel


class Category(BaseModel):
    """
    Car category / type (e.g., Sedan, SUV, Truck, Luxury, Economy).

    Fields:
    - name: unique category name
    - description: optional text description
    - created_at, updated_at: timestamps
    """
    name = models.CharField(
        max_length=255,
        verbose_name="Category Name"
    )
    description = models.TextField(
        verbose_name="Description"
    )

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'categories'
        verbose_name = "Category"
        verbose_name_plural = "Categories"


class Brand(BaseModel):
    """
    Car category / type (e.g., Sedan, SUV, Truck, Luxury, Economy).

    Fields:
    - name: unique category name
    - description: optional text description
    - created_at, updated_at: timestamps
    """
    name = models.CharField(
        max_length=128,
        verbose_name="Brand Name"
    )
    description = models.TextField(
        verbose_name="Description"
    )

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'brands'
        verbose_name = "Brand"
        verbose_name_plural = "Brands"


class CarModel(BaseModel):
    """
    Car category / type (e.g., Sedan, SUV, Truck, Luxury, Economy).

    Fields:
    - name: unique category name
    - description: optional text description
    - created_at, updated_at: timestamps
    """
    name = models.CharField(
        max_length=255,
        verbose_name="Car Name"
    )
    description = models.TextField(
        verbose_name="Description"
    )
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name='models')

    def __str__(self):
        return self.name

    class Meta:
        db_table = "car_models"
        verbose_name = "Car Model"
        verbose_name_plural = "Car Models"


class Color(BaseModel):
    """
    Car color options.

    Fields:
    - name: unique color name (e.g., Red, Blue, Black)
    - hex_code: optional hex code for color representation
    - created_at, updated_at: timestamps
    """
    name = models.CharField(
        max_length=255,
        verbose_name="Color Name"
    )
    hex_code = models.CharField(
        max_length=7,
        verbose_name="Hex Code"
    )

    def __str__(self):
        return self.name

    class Meta:
        db_table = "car_colors"
        verbose_name = "Car Color"
        verbose_name_plural = "Car Colors"


class TransmissionStatus(models.TextChoices):
    AUTOMATIC = 'automatic', 'Automatic'
    MANUAL = 'manual', 'Manual'


class FuelTypeStatus(models.TextChoices):
    PETROL = 'petrol', 'Petrol'
    DIESEL = 'diesel', 'Diesel'
    ELECTRIC = 'electric', 'Electric'
    HYBRID = 'hybrid', 'Hybrid'


class Car(BaseModel):
    """
    Represents a car available for rental.

    Fields:
    - category: FK → Category
    - model: e.g. Camry, X5 FK → Category
    - color: car color FK → Category
    - year: manufacture year
    - license_plate: unique plate number
    - daily_rate: Decimal rental price per day
    - is_available: boolean availability flag
    - image: car photo (ImageField via Pillow)
    - description: optional details
    - seats: integer number of seats
    - transmission: choices (automatic / manual)
    - fuel_type: choices (petrol / diesel / electric / hybrid)
    - created_at, updated_at: timestamps
"""

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="cars",
        verbose_name="Category"
    )
    model = models.ForeignKey(
        CarModel,
        on_delete=models.CASCADE,
        related_name="cars",
        verbose_name="Car Model"
    )
    color = models.ManyToManyField(
        Color,
        related_name="cars",
        verbose_name="Color"
    )
    year = models.DateTimeField(
        verbose_name="Manufacture Year"
    )
    license_plate = models.IntegerField(
        unique=True,
        verbose_name="License Plate"
    )

    daily_rate = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Daily Rental Rate"
    )
    is_available = models.BooleanField(
        default=True,
        verbose_name="Is Available"
    )
    image = models.ImageField(
        upload_to='cars/',
        verbose_name="Car Image"
    )

    description = models.TextField(
        verbose_name="Description"
    )

    seats = models.IntegerField(
        verbose_name="Number of Seats"
    )
    transmission = models.CharField(
        max_length=20,
        choices=TransmissionStatus.choices,
        verbose_name="Transmission Type"
    )

    fuel_type = models.CharField(
        max_length=20,
        choices=FuelTypeStatus.choices,
        verbose_name="Fuel Type"
    )

    def __str__(self):
        return self.model.name

    def __int__(self):
        return self.id

    class Meta:
        db_table = "cars"
        verbose_name = "Car"
        verbose_name_plural = "Cars"
