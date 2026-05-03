# Liquor Shop Server

## Description

A Django REST API backend for a liquor shop application.

## Features

- Banner management
- Category management
- Product management
- PostgreSQL database with Neon
- Supabase storage for images
- Swagger/OpenAPI documentation with drf-yasg
- CORS support
- Filtering, searching, and ordering with django-filter
- Pagination

## Installation

### Prerequisites

- Python 3.11+
- Virtual environment (recommended)

### Steps

1. **Clone or navigate to the project directory**
   ```bash
   cd liquor-shop-server
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv .venv
   .venv\Scripts\activate

   # macOS/Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**
   Make sure `.env` file is present in the project root with the following variables:
   ```env
   SECRET_KEY=your-django-secret-key
   
   # PostgreSQL (Neon)
   DB_NAME=your-db-name
   DB_USER=your-db-user
   DB_PASSWORD=your-db-password
   DB_HOST=your-db-host
   DB_PORT=5432

   # Supabase
   SUPABASE_URL=your-supabase-url
   SUPABASE_KEY=your-supabase-key
   SUPABASE_BUCKET=shop_images
   
   FRONTEND_URL=http://localhost:5173
   ```

5. **Apply database migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

## Running the Project

```bash
python manage.py runserver
```

The server will be available at `http://127.0.0.1:8000/`

## API Documentation

- Swagger UI: `http://127.0.0.1:8000/swagger/`
- ReDoc: `http://127.0.0.1:8000/redoc/`

## Available Endpoints

- Banners: `/api/banners/`
- Categories: `/api/categories/`
- Products: `/api/products/`

## Technologies Used

- Django 5.2.13
- Django REST Framework 3.17.1
- PostgreSQL (Neon)
- Supabase Storage
- drf-yasg (Swagger/OpenAPI)
- django-cors-headers
- django-filter
