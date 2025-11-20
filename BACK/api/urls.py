from django.urls import path, include
from rest_framework import routers
from .views import ProductoViewSet, hola_api

router = routers.DefaultRouter()
router.register(r'productos', ProductoViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('hola/', hola_api),
]
