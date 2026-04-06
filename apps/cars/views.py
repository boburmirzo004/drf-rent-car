from rest_framework.generics import ListAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.viewsets import ModelViewSet

from apps.cars.models import Car
from apps.cars.serializers import CarListSerializer, CarDetailSerializer, CarCreateUpdateSerializer


class CarViewSet(ModelViewSet):
    """Full CRUD for Car model — list, create, retrieve, update, partial_update, destroy."""
    queryset = Car.objects.all()

    def get_permissions(self):
        if self.request.method == 'GET':
            return [AllowAny()]
        return [IsAuthenticated()]

    def get_serializer_class(self):
        if self.action == 'list':
            return CarListSerializer
        elif self.action == 'retrieve':
            return CarDetailSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return CarCreateUpdateSerializer
        return CarDetailSerializer


class CategoryListAPIView(ListAPIView):
    """GET /api/v1/cars/categories/ — List all car categories."""
    pass
