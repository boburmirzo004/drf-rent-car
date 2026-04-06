from django.core.management.base import BaseCommand
from apps.cars.models import Category, Brand, CarModel, Color, Car


class Command(BaseCommand):
    help = 'Seed fake car data'

    def handle(self, *args, **kwargs):

        # Categorylar
        categories = [
            Category.objects.create(name="SUV", description="Sport Utility Vehicle"),
            Category.objects.create(name="Sedan", description="Klassik sedan"),
            Category.objects.create(name="Truck", description="Yuk mashinalari"),
        ]

        # Brandlar
        brands = [
            Brand.objects.create(name="Toyota", description="Yaponiya brendi"),
            Brand.objects.create(name="BMW", description="Germaniya brendi"),
            Brand.objects.create(name="Chevrolet", description="Amerika brendi"),
        ]

        # CarModellar
        car_models = [
            CarModel.objects.create(name="Camry", description="Toyota Camry", brand=brands[0]),
            CarModel.objects.create(name="Corolla", description="Toyota Corolla", brand=brands[0]),
            CarModel.objects.create(name="Land Cruiser", description="Toyota Land Cruiser", brand=brands[0]),
            CarModel.objects.create(name="X5", description="BMW X5", brand=brands[1]),
            CarModel.objects.create(name="M3", description="BMW M3", brand=brands[1]),
            CarModel.objects.create(name="Malibu", description="Chevrolet Malibu", brand=brands[2]),
        ]

        # Colorlar
        colors = [
            Color.objects.create(name="Black", hex_code="#000000"),
            Color.objects.create(name="White", hex_code="#FFFFFF"),
            Color.objects.create(name="Red", hex_code="#FF0000"),
            Color.objects.create(name="Blue", hex_code="#0000FF"),
        ]

        # 10 ta Car
        cars_data = [
            dict(year="2022-01-01", license_plate=10001, daily_rate="50.00", seats=5, transmission="automatic", fuel_type="petrol",   category=categories[0], model=car_models[2], description="Katta va qulay SUV"),
            dict(year="2021-01-01", license_plate=10002, daily_rate="40.00", seats=5, transmission="automatic", fuel_type="petrol",   category=categories[1], model=car_models[0], description="Toyota Camry sedan"),
            dict(year="2020-01-01", license_plate=10003, daily_rate="30.00", seats=5, transmission="manual",    fuel_type="diesel",   category=categories[1], model=car_models[1], description="Iqtisodli Corolla"),
            dict(year="2023-01-01", license_plate=10004, daily_rate="80.00", seats=5, transmission="automatic", fuel_type="petrol",   category=categories[0], model=car_models[3], description="BMW X5 luxury"),
            dict(year="2022-06-01", license_plate=10005, daily_rate="90.00", seats=4, transmission="automatic", fuel_type="petrol",   category=categories[1], model=car_models[4], description="BMW M3 sport"),
            dict(year="2021-03-01", license_plate=10006, daily_rate="35.00", seats=5, transmission="automatic", fuel_type="petrol",   category=categories[1], model=car_models[5], description="Chevrolet Malibu"),
            dict(year="2019-01-01", license_plate=10007, daily_rate="25.00", seats=5, transmission="manual",    fuel_type="diesel",   category=categories[1], model=car_models[1], description="Arzon Corolla"),
            dict(year="2023-05-01", license_plate=10008, daily_rate="60.00", seats=7, transmission="automatic", fuel_type="hybrid",   category=categories[0], model=car_models[2], description="Hybrid Land Cruiser"),
            dict(year="2022-09-01", license_plate=10009, daily_rate="45.00", seats=5, transmission="automatic", fuel_type="electric", category=categories[1], model=car_models[0], description="Elektr Camry"),
            dict(year="2020-11-01", license_plate=10010, daily_rate="55.00", seats=6, transmission="automatic", fuel_type="diesel",   category=categories[2], model=car_models[2], description="Yuk tashuvchi"),
        ]

        for data in cars_data:
            car = Car.objects.create(**data, image="cars/default.jpg", is_available=True)
            car.color.add(colors[0], colors[1])

        self.stdout.write(self.style.SUCCESS("10 ta mashina muvaffaqiyatli yaratildi!"))