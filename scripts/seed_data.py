import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.products.models import Category, Product
from django.contrib.auth import get_user_model

User = get_user_model()

def create_sample_data():
    # Create a sample user
    user, created = User.objects.get_or_create(
        email='testuser@example.com',
        defaults={
            'username': 'testuser',
            'first_name': 'Test',
            'last_name': 'User'
        }
    )
    if created:
        user.set_password('testpass123')
        user.save()
        print(f"Created user: {user.email}")

    # Create categories
    categories_data = [
        {
            'title': 'Electronics',
            'description': 'Electronic devices and gadgets'
        },
        {
            'title': 'Clothing',
            'description': 'Fashion and apparel items'
        },
        {
            'title': 'Books',
            'description': 'Books and educational materials'
        },
        {
            'title': 'Home & Garden',
            'description': 'Home improvement and garden supplies'
        }
    ]

    categories = []
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            title=cat_data['title'],
            defaults={'description': cat_data['description']}
        )
        categories.append(category)
        if created:
            print(f"Created category: {category.title}")

    # Create products
    products_data = [
        {
            'title': 'iPhone 15 Pro',
            'price': 999.99,
            'description': 'Latest iPhone with advanced features',
            'category': categories[0]  # Electronics
        },
        {
            'title': 'Samsung Galaxy S24',
            'price': 899.99,
            'description': 'Powerful Android smartphone',
            'category': categories[0]  # Electronics
        },
        {
            'title': 'Nike Air Max',
            'price': 129.99,
            'description': 'Comfortable running shoes',
            'category': categories[1]  # Clothing
        },
        {
            'title': 'Python Programming Book',
            'price': 49.99,
            'description': 'Learn Python programming from scratch',
            'category': categories[2]  # Books
        },
        {
            'title': 'Garden Tool Set',
            'price': 79.99,
            'description': 'Complete set of garden tools',
            'category': categories[3]  # Home & Garden
        }
    ]

    for prod_data in products_data:
        product, created = Product.objects.get_or_create(
            title=prod_data['title'],
            defaults={
                'price': prod_data['price'],
                'description': prod_data['description'],
                'category': prod_data['category'],
                'created_by': user
            }
        )
        if created:
            print(f"Created product: {product.title}")

    print("Sample data creation completed!")

if __name__ == '__main__':
    create_sample_data()
