# 🏪 Grocery Store Management System

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)](https://flask.palletsprojects.com)
[![SQLite](https://img.shields.io/badge/SQLite-Database-lightblue.svg)](https://sqlite.org)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A comprehensive grocery store management system built with Python Flask backend, HTML/CSS/JavaScript frontend, and SQLite database. Features modern UI with animations, real-time inventory tracking, and order management.

## Features

### 🏪 **Store Management**
- **Product Management**: Add, edit, delete, and view products with categories, pricing, and SKU tracking
- **Category Management**: Organize products into categories with descriptions
- **Inventory Tracking**: Real-time stock levels with low-stock alerts
- **Order Management**: Create and manage customer orders with status tracking

### 📊 **Dashboard & Analytics**
- Real-time statistics dashboard
- Low stock item alerts
- Order tracking and status management
- Product and category overview

### 🛒 **Order Processing**
- Create new orders with multiple products
- Automatic inventory deduction
- Order status management (pending, completed, cancelled)
- Customer information tracking

## Technology Stack

- **Backend**: Python Flask with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, JavaScript (ES6+), Bootstrap 5
- **Database**: SQLite (easily configurable for other databases)
- **API**: RESTful API with JSON responses
- **UI/UX**: Responsive design with modern Bootstrap components

## Project Structure

```
grocery-store-management/
├── backend/
│   ├── app.py                 # Main Flask application
│   ├── requirements.txt       # Python dependencies
│   ├── seed_data.py          # Sample data seeder
│   ├── templates/
│   │   └── index.html        # Main frontend template
│   └── static/
│       ├── css/
│       │   └── style.css     # Custom styles
│       └── js/
│           └── app.js        # Frontend JavaScript
└── README.md                 # This file
```

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone or Download the Project
```bash
# If using git
git clone <repository-url>
cd grocery-store-management

# Or download and extract the project files
```

### Step 2: Install Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### Step 3: Initialize the Database
```bash
# Run the application to create the database
python app.py

# Or seed with sample data
python seed_data.py
```

### Step 4: Start the Application
```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## API Endpoints

### Categories
- `GET /api/categories` - Get all categories
- `POST /api/categories` - Create new category
- `PUT /api/categories/{id}` - Update category
- `DELETE /api/categories/{id}` - Delete category

### Products
- `GET /api/products` - Get all products
- `POST /api/products` - Create new product
- `PUT /api/products/{id}` - Update product
- `DELETE /api/products/{id}` - Delete product

### Inventory
- `GET /api/inventory` - Get inventory status
- `PUT /api/inventory/{product_id}` - Update inventory

### Orders
- `GET /api/orders` - Get all orders
- `POST /api/orders` - Create new order
- `PUT /api/orders/{id}` - Update order status

### Dashboard
- `GET /api/dashboard/stats` - Get dashboard statistics

## Usage Guide

### 1. **Getting Started**
- Open your browser and navigate to `http://localhost:5000`
- The dashboard will show you an overview of your store's statistics

### 2. **Managing Categories**
- Click on "Categories" in the navigation
- Add new categories to organize your products
- Edit or delete existing categories as needed

### 3. **Managing Products**
- Click on "Products" in the navigation
- Add new products with details like name, price, category, and SKU
- Set initial inventory quantities
- Edit or delete products as needed

### 4. **Inventory Management**
- Click on "Inventory" to view stock levels
- Products with low stock will be highlighted
- Update quantities directly from the inventory page

### 5. **Processing Orders**
- Click on "Orders" to view all orders
- Create new orders by selecting products and quantities
- Update order status as they are processed

## Database Schema

### Categories Table
- `id` (Primary Key)
- `name` (Unique)
- `description`
- `created_at`

### Products Table
- `id` (Primary Key)
- `name`
- `description`
- `price`
- `category_id` (Foreign Key)
- `sku` (Unique)
- `created_at`

### Inventory Table
- `id` (Primary Key)
- `product_id` (Foreign Key, Unique)
- `quantity`
- `min_stock_level`
- `last_updated`

### Orders Table
- `id` (Primary Key)
- `customer_name`
- `customer_email`
- `total_amount`
- `status`
- `created_at`

### Order Items Table
- `id` (Primary Key)
- `order_id` (Foreign Key)
- `product_id` (Foreign Key)
- `quantity`
- `price`

## Customization

### Adding New Features
1. **Backend**: Add new routes in `app.py` and corresponding database models
2. **Frontend**: Add new sections in `index.html` and corresponding JavaScript functions in `app.js`
3. **Styling**: Modify `style.css` for custom styling

### Database Configuration
To use a different database (PostgreSQL, MySQL, etc.), update the `SQLALCHEMY_DATABASE_URI` in `app.py`:

```python
# For PostgreSQL
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://username:password@localhost/dbname'

# For MySQL
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://username:password@localhost/dbname'
```

## Sample Data

The system comes with sample data including:
- 6 product categories
- 17 sample products across all categories
- 3 sample orders with various statuses
- Realistic inventory levels and pricing

## Troubleshooting

### Common Issues

1. **Port Already in Use**
   - Change the port in `app.py`: `app.run(debug=True, host='0.0.0.0', port=5001)`

2. **Database Issues**
   - Delete `grocery_store.db` and restart the application
   - Run `python seed_data.py` to recreate with sample data

3. **Dependencies Issues**
   - Ensure you're using Python 3.7+
   - Try: `pip install --upgrade pip` then `pip install -r requirements.txt`

## Future Enhancements

- User authentication and role-based access
- Barcode scanning integration
- Advanced reporting and analytics
- Multi-store support
- Email notifications for low stock
- Customer management system
- Payment processing integration
- Mobile app support

## License

This project is open source and available under the MIT License.

## Support

For support or questions, please create an issue in the project repository or contact the development team.
