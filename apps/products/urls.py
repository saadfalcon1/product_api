from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .search import ProductDocumentView

router = DefaultRouter()
router.register(r'categories', views.CategoryViewSet)
router.register(r'products', views.ProductViewSet)
router.register(r'search/products', ProductDocumentView, basename='productdocument')

urlpatterns = [
    path('', include(router.urls)),
]
