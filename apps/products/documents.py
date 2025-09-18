from django_elasticsearch_dsl import Document, fields
from django_elasticsearch_dsl.registries import registry
from .models import Product, Category

@registry.register_document
class ProductDocument(Document):
    category = fields.ObjectField(properties={
        'id': fields.IntegerField(),
        'title': fields.TextField(),
        'description': fields.TextField(),
    })
    
    created_by = fields.ObjectField(properties={
        'id': fields.IntegerField(),
        'username': fields.TextField(),
        'first_name': fields.TextField(),
        'last_name': fields.TextField(),
    })
    
    class Index:
        name = 'products'
        settings = {
            'number_of_shards': 1,
            'number_of_replicas': 0
        }
    
    class Django:
        model = Product
        fields = [
            'id',
            'title',
            'price',
            'description',
            'is_active',
            'created_at',
            'updated_at',
        ]
        related_models = [Category]
    
    def get_queryset(self):
        return super().get_queryset().select_related('category', 'created_by')
    
    def get_instances_from_related(self, related_instance):
        if isinstance(related_instance, Category):
            return related_instance.products.all()
