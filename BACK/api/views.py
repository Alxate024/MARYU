from rest_framework import viewsets
from .models import Producto
from .serializers import ProductoSerializer

# ViewSet para CRUD de Productos
class ProductoViewSet(viewsets.ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer


# Endpoint de prueba
from django.http import JsonResponse

def hola_api(request):
    return JsonResponse({"mensaje": "Hola desde la API!"})
