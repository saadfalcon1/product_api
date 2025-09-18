from django.core.management.base import BaseCommand
from django_elasticsearch_dsl.management.commands.search_index import Command as ESCommand

class Command(BaseCommand):
    help = 'Rebuild Elasticsearch index for products'
    
    def handle(self, *args, **options):
        es_command = ESCommand()
        es_command.handle(action='rebuild', models=['apps.products.Product'], force=True)
        self.stdout.write(
            self.style.SUCCESS('Successfully rebuilt Elasticsearch index for products')
        )
