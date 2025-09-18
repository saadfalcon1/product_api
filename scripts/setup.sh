# Build and start services
echo "Building and starting services..."
docker-compose up --build -d

# Wait for services to be ready
echo "Waiting for services to be ready..."
sleep 30

# Create superuser
echo "Creating superuser..."
docker-compose exec web python manage.py createsuperuser --noinput --email admin@example.com --username admin || true

# Rebuild search index
echo "Rebuilding search index..."
docker-compose exec web python manage.py search_index --rebuild -f

echo "Setup complete!"
echo "Access the API at: http://localhost:8000"
echo "Access the admin at: http://localhost:8000/admin/"
echo "Default admin credentials: admin@example.com / admin"
