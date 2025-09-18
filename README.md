# Django Product API

A comprehensive Django REST Framework application for managing products with JWT authentication, PostgreSQL database, and Elasticsearch search functionality.

## Features

- **JWT Authentication**: Secure user authentication with access and refresh tokens
- **Product CRUD**: Complete Create, Read, Update, Delete operations for products
- **Category Management**: Organize products into categories
- **Elasticsearch Search**: Advanced search functionality with full-text search
- **PostgreSQL Database**: Robust relational database for data persistence
- **Docker Compose**: Easy deployment and development setup
- **RESTful API**: Well-structured API endpoints following REST principles

## Models

### Category
- `title`: Category name
- `description`: Category description
- `image`: Category image (optional)

### Product
- `title`: Product name
- `price`: Product price (decimal)
- `image`: Product image (optional)
- `description`: Product description
- `category`: Foreign key to Category
- `created_by`: Foreign key to User

## API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/logout/` - User logout
- `GET /api/auth/profile/` - Get user profile
- `POST /api/auth/token/refresh/` - Refresh access token

### Categories
- `GET /api/categories/` - List all categories
- `POST /api/categories/` - Create new category
- `GET /api/categories/{id}/` - Get category details
- `PUT /api/categories/{id}/` - Update category
- `DELETE /api/categories/{id}/` - Delete category

### Products
- `GET /api/products/` - List all products
- `POST /api/products/` - Create new product
- `GET /api/products/{id}/` - Get product details
- `PUT /api/products/{id}/` - Update product
- `DELETE /api/products/{id}/` - Delete product
- `GET /api/products/my_products/` - Get current user's products
- `GET /api/products/by_category/?category_id={id}` - Get products by category

### Search
- `GET /api/search/products/` - Search products using Elasticsearch
- Query parameters: `search`, `category`, `min_price`, `max_price`, `ordering`

## Setup and Installation

### Using Docker Compose (Recommended)

1. Clone the repository
2. Create a `.env` file with your environment variables
3. Run the setup script:
   \`\`\`bash
   chmod +x scripts/setup.sh
   ./scripts/setup.sh
   \`\`\`

### Manual Setup

1. Install dependencies:
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

2. Set up PostgreSQL and Elasticsearch

3. Run migrations:
   \`\`\`bash
   python manage.py migrate
   \`\`\`

4. Create superuser:
   \`\`\`bash
   python manage.py createsuperuser
   \`\`\`

5. Rebuild search index:
   \`\`\`bash
   python manage.py search_index --rebuild -f
   \`\`\`

6. Run the server:
   \`\`\`bash
   python manage.py runserver
   \`\`\`

## Environment Variables

- `SECRET_KEY`: Django secret key
- `DEBUG`: Debug mode (True/False)
- `DB_NAME`: PostgreSQL database name
- `DB_USER`: PostgreSQL username
- `DB_PASSWORD`: PostgreSQL password
- `DB_HOST`: PostgreSQL host
- `DB_PORT`: PostgreSQL port
- `ELASTICSEARCH_HOST`: Elasticsearch host URL

## Usage Examples

### Register a new user
\`\`\`bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "username": "testuser",
    "first_name": "Test",
    "last_name": "User",
    "password": "securepassword123",
    "password_confirm": "securepassword123"
  }'
\`\`\`

### Create a product
\`\`\`bash
curl -X POST http://localhost:8000/api/products/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -d '{
    "title": "New Product",
    "price": 99.99,
    "description": "Product description",
    "category": 1
  }'
\`\`\`

### Search products
\`\`\`bash
curl "http://localhost:8000/api/search/products/?search=phone&min_price=100&max_price=1000"
\`\`\`

## Development

The application is structured using Django apps:
- `apps.authentication`: User authentication and management
- `apps.products`: Product and category management

Key features:
- JWT token-based authentication
- Permission-based access control
- Elasticsearch integration for search
- Docker containerization
- Nginx reverse proxy for production

## Testing

Run tests with:
\`\`\`bash
python manage.py test
\`\`\`

## Production Deployment

1. Set `DEBUG=False` in environment variables
2. Configure proper `SECRET_KEY`
3. Set up SSL certificates
4. Configure proper database credentials
5. Use production-grade Elasticsearch cluster
