from rest_framework import serializers

from apps.cars.models import Category, Car


class CategorySerializer(serializers.ModelSerializer):
    """Serializes car categories."""
    class Meta:
        model = Category
        fields = "__all__"


class CarListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for car list views."""
    class Meta:
        model = Car
        fields = "__all__"


class CarDetailSerializer(serializers.ModelSerializer):
    """Full serializer for car detail view."""
    class Meta:
        model = Car
        fields = "__all__"



class CarCreateUpdateSerializer(serializers.ModelSerializer):
    """Validates input for car creation and update."""
    class Meta:
        model = Car
        fields = "__all__"
