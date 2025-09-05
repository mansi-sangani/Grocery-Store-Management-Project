from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from datetime import datetime
import os
from sqlalchemy.exc import IntegrityError

app = Flask(__name__)
CORS(app)

# Database configuration
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{os.path.join(basedir, "grocery_store.db")}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Models
class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    products = db.relationship('Product', backref='category', lazy=True)

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=False)
    sku = db.Column(db.String(50), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    inventory = db.relationship('Inventory', backref='product', lazy=True, uselist=False)
    order_items = db.relationship('OrderItem', backref='product', lazy=True)

class Inventory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False, unique=True)
    quantity = db.Column(db.Integer, default=0)
    min_stock_level = db.Column(db.Integer, default=10)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_name = db.Column(db.String(200), nullable=False)
    customer_email = db.Column(db.String(200))
    total_amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    items = db.relationship('OrderItem', backref='order', lazy=True)

class OrderItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('order.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)

# API Routes
@app.route('/')
def index():
    return render_template('index.html')

# Category routes
@app.route('/api/categories', methods=['GET'])
def get_categories():
    categories = Category.query.all()
    return jsonify([{
        'id': cat.id,
        'name': cat.name,
        'description': cat.description,
        'created_at': cat.created_at.isoformat()
    } for cat in categories])

@app.route('/api/categories', methods=['POST'])
def create_category():
    data = request.get_json()
    category = Category(name=data['name'], description=data.get('description', ''))
    db.session.add(category)
    db.session.commit()
    return jsonify({'id': category.id, 'message': 'Category created successfully'}), 201

@app.route('/api/categories/<int:category_id>', methods=['PUT'])
def update_category(category_id):
    category = Category.query.get_or_404(category_id)
    data = request.get_json()
    category.name = data.get('name', category.name)
    category.description = data.get('description', category.description)
    db.session.commit()
    return jsonify({'message': 'Category updated successfully'})

@app.route('/api/categories/<int:category_id>', methods=['DELETE'])
def delete_category(category_id):
    category = Category.query.get_or_404(category_id)
    db.session.delete(category)
    db.session.commit()
    return jsonify({'message': 'Category deleted successfully'})

# Product routes
@app.route('/api/products', methods=['GET'])
def get_products():
    products = Product.query.all()
    return jsonify([{
        'id': prod.id,
        'name': prod.name,
        'description': prod.description,
        'price': prod.price,
        'category_id': prod.category_id,
        'category_name': prod.category.name if prod.category else None,
        'sku': prod.sku,
        'inventory': {
            'quantity': prod.inventory.quantity if prod.inventory else 0,
            'min_stock_level': prod.inventory.min_stock_level if prod.inventory else 10
        } if prod.inventory else {'quantity': 0, 'min_stock_level': 10},
        'created_at': prod.created_at.isoformat()
    } for prod in products])

@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.get_json()
    try:
        product = Product(
            name=data['name'],
            description=data.get('description', ''),
            price=data['price'],
            category_id=data['category_id'],
            sku=data['sku']
        )
        db.session.add(product)
        db.session.flush()

        # Create inventory entry
        inventory = Inventory(product_id=product.id, quantity=data.get('quantity', 0))
        db.session.add(inventory)
        db.session.commit()

        return jsonify({'id': product.id, 'message': 'Product created successfully'}), 201
    except IntegrityError as exc:
        db.session.rollback()
        return jsonify({'error': 'SKU must be unique', 'details': str(exc.orig)}), 400

@app.route('/api/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    product = Product.query.get_or_404(product_id)
    data = request.get_json()
    product.name = data.get('name', product.name)
    product.description = data.get('description', product.description)
    product.price = data.get('price', product.price)
    product.category_id = data.get('category_id', product.category_id)
    product.sku = data.get('sku', product.sku)
    
    # Update inventory if provided
    if 'quantity' in data and product.inventory:
        product.inventory.quantity = data['quantity']
        product.inventory.last_updated = datetime.utcnow()
    try:
        db.session.commit()
        return jsonify({'message': 'Product updated successfully'})
    except IntegrityError as exc:
        db.session.rollback()
        return jsonify({'error': 'SKU must be unique', 'details': str(exc.orig)}), 400

@app.route('/api/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    product = Product.query.get_or_404(product_id)

    # Delete related order items and inventory first to satisfy FK constraints
    OrderItem.query.filter_by(product_id=product_id).delete(synchronize_session=False)
    Inventory.query.filter_by(product_id=product_id).delete(synchronize_session=False)

    db.session.delete(product)
    db.session.commit()
    return jsonify({'message': 'Product deleted successfully'})

# Inventory routes
@app.route('/api/inventory', methods=['GET'])
def get_inventory():
    inventory = db.session.query(Inventory, Product).join(Product).all()
    return jsonify([{
        'id': inv.id,
        'product_id': inv.product_id,
        'product_name': prod.name,
        'sku': prod.sku,
        'quantity': inv.quantity,
        'min_stock_level': inv.min_stock_level,
        'last_updated': inv.last_updated.isoformat(),
        'low_stock': inv.quantity <= inv.min_stock_level
    } for inv, prod in inventory])

@app.route('/api/inventory/<int:product_id>', methods=['PUT'])
def update_inventory(product_id):
    inventory = Inventory.query.filter_by(product_id=product_id).first()
    if not inventory:
        return jsonify({'error': 'Inventory not found'}), 404
    
    data = request.get_json()
    inventory.quantity = data.get('quantity', inventory.quantity)
    inventory.min_stock_level = data.get('min_stock_level', inventory.min_stock_level)
    inventory.last_updated = datetime.utcnow()
    db.session.commit()
    return jsonify({'message': 'Inventory updated successfully'})

# Order routes
@app.route('/api/orders', methods=['GET'])
def get_orders():
    orders = Order.query.all()
    return jsonify([{
        'id': order.id,
        'customer_name': order.customer_name,
        'customer_email': order.customer_email,
        'total_amount': order.total_amount,
        'status': order.status,
        'created_at': order.created_at.isoformat(),
        'items': [{
            'id': item.id,
            'product_name': item.product.name,
            'quantity': item.quantity,
            'price': item.price
        } for item in order.items]
    } for order in orders])

@app.route('/api/orders', methods=['POST'])
def create_order():
    data = request.get_json()
    order = Order(
        customer_name=data['customer_name'],
        customer_email=data.get('customer_email', ''),
        total_amount=data['total_amount'],
        status=data.get('status', 'pending')
    )
    db.session.add(order)
    db.session.flush()  # Get the order ID
    
    # Add order items
    for item_data in data['items']:
        order_item = OrderItem(
            order_id=order.id,
            product_id=item_data['product_id'],
            quantity=item_data['quantity'],
            price=item_data['price']
        )
        db.session.add(order_item)
        
        # Update inventory
        inventory = Inventory.query.filter_by(product_id=item_data['product_id']).first()
        if inventory:
            inventory.quantity -= item_data['quantity']
            inventory.last_updated = datetime.utcnow()
    
    db.session.commit()
    return jsonify({'id': order.id, 'message': 'Order created successfully'}), 201

@app.route('/api/orders/<int:order_id>', methods=['PUT'])
def update_order_status(order_id):
    order = Order.query.get_or_404(order_id)
    data = request.get_json()
    order.status = data.get('status', order.status)
    db.session.commit()
    return jsonify({'message': 'Order status updated successfully'})

# Dashboard stats
@app.route('/api/dashboard/stats', methods=['GET'])
def get_dashboard_stats():
    total_products = Product.query.count()
    total_categories = Category.query.count()
    total_orders = Order.query.count()
    low_stock_items = db.session.query(Inventory).filter(Inventory.quantity <= Inventory.min_stock_level).count()
    
    return jsonify({
        'total_products': total_products,
        'total_categories': total_categories,
        'total_orders': total_orders,
        'low_stock_items': low_stock_items
    })

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
