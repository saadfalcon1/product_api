from elasticsearch_dsl import Q
from django_elasticsearch_dsl_drf.constants import LOOKUP_FILTER_RANGE, LOOKUP_QUERY_GT, LOOKUP_QUERY_GTE, LOOKUP_QUERY_LT, LOOKUP_QUERY_LTE
from django_elasticsearch_dsl_drf.filter_backends import (
    FilteringFilterBackend,
    SearchFilterBackend,
    OrderingFilterBackend,
    DefaultOrderingFilterBackend,
    CompoundSearchFilterBackend
)
from django_elasticsearch_dsl_drf.viewsets import DocumentViewSet
from django_elasticsearch_dsl_drf.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .documents import ProductDocument
from .serializers import ProductListSerializer

class ProductSearchPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100

class ProductDocumentView(DocumentViewSet):
    document = ProductDocument
    serializer_class = ProductListSerializer
    pagination_class = ProductSearchPagination
    permission_classes = [IsAuthenticatedOrReadOnly]
    
    filter_backends = [
        FilteringFilterBackend,
        OrderingFilterBackend,
        DefaultOrderingFilterBackend,
        CompoundSearchFilterBackend,
    ]
    
    # Define search fields
    search_fields = (
        'title',
        'description',
        'category.title',
        'category.description',
    )
    
    # Define filter fields
    filter_fields = {
        'id': {
            'field': 'id',
            'lookups': [
                LOOKUP_FILTER_RANGE,
                LOOKUP_QUERY_GT,
                LOOKUP_QUERY_GTE,
                LOOKUP_QUERY_LT,
                LOOKUP_QUERY_LTE,
            ],
        },
        'price': {
            'field': 'price',
            'lookups': [
                LOOKUP_FILTER_RANGE,
                LOOKUP_QUERY_GT,
                LOOKUP_QUERY_GTE,
                LOOKUP_QUERY_LT,
                LOOKUP_QUERY_LTE,
            ],
        },
        'category': 'category.id',
        'is_active': 'is_active',
        'created_at': 'created_at',
    }
    
    # Define ordering fields
    ordering_fields = {
        'id': 'id',
        'title': 'title.raw',
        'price': 'price',
        'created_at': 'created_at',
    }
    
    # Specify default ordering
    ordering = ('-created_at',)
    
    # Compound search backend
    simple_query_string_search_fields = (
        'title',
        'description',
        'category.title',
    )
    
    def get_queryset(self):
        # Filter only active products
        return super().get_queryset().filter('term', is_active=True)
