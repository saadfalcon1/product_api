from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django_elasticsearch_dsl.registries import registry
from .models import Product

@receiver(post_save, sender=Product)
def update_document(sender, **kwargs):
    """Update the ProductDocument in Elasticsearch when a Product is saved."""
    app_label = kwargs['instance']._meta.app_label
    model_name = kwargs['instance']._meta.model_name
    instance = kwargs['instance']
    
    if app_label == 'products' and model_name == 'product':
        instances = [instance]
        for doc in registry.get_documents(models=[sender]):
            doc().update(instances)

@receiver(post_delete, sender=Product)
def delete_document(sender, **kwargs):
    """Delete the ProductDocument from Elasticsearch when a Product is deleted."""
    app_label = kwargs['instance']._meta.app_label
    model_name = kwargs['instance']._meta.model_name
    instance = kwargs['instance']
    
    if app_label == 'products' and model_name == 'product':
        instances = [instance]
        for doc in registry.get_documents(models=[sender]):
            doc().update(instances, action='delete')
