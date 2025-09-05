from app import app, db, Category, Product, Inventory, Order, OrderItem
from datetime import datetime

def seed_data():
    with app.app_context():
        # Create tables
        db.create_all()
        
        # Clear existing data
        db.session.query(OrderItem).delete()
        db.session.query(Order).delete()
        db.session.query(Inventory).delete()
        db.session.query(Product).delete()
        db.session.query(Category).delete()
        db.session.commit()
        
        # Create categories
        categories_data = [
            {'name': 'Fruits & Vegetables', 'description': 'Fresh fruits and vegetables'},
            {'name': 'Dairy Products', 'description': 'Milk, cheese, yogurt, and other dairy items'},
            {'name': 'Meat & Seafood', 'description': 'Fresh meat, poultry, and seafood'},
            {'name': 'Bakery', 'description': 'Bread, pastries, and baked goods'},
            {'name': 'Pantry Staples', 'description': 'Rice, pasta, canned goods, and spices'},
            {'name': 'Beverages', 'description': 'Soft drinks, juices, and other beverages'}
        ]
        
        categories = []
        for cat_data in categories_data:
            category = Category(**cat_data)
            db.session.add(category)
            categories.append(category)
        
        db.session.commit()
        
        # Create products
        products_data = [
            # Fruits & Vegetables
            {'name': 'Organic Bananas', 'description': 'Fresh organic bananas', 'price': 2.99, 'category_id': 1, 'sku': 'BAN001', 'quantity': 50},
            {'name': 'Red Apples', 'description': 'Crisp red apples', 'price': 3.49, 'category_id': 1, 'sku': 'APP001', 'quantity': 30},
            {'name': 'Carrots', 'description': 'Fresh carrots', 'price': 1.99, 'category_id': 1, 'sku': 'CAR001', 'quantity': 25},
            {'name': 'Spinach', 'description': 'Fresh spinach leaves', 'price': 2.49, 'category_id': 1, 'sku': 'SPI001', 'quantity': 15},
            
            # Dairy Products
            {'name': 'Whole Milk', 'description': 'Fresh whole milk', 'price': 3.99, 'category_id': 2, 'sku': 'MIL001', 'quantity': 20},
            {'name': 'Cheddar Cheese', 'description': 'Sharp cheddar cheese', 'price': 4.99, 'category_id': 2, 'sku': 'CHE001', 'quantity': 12},
            {'name': 'Greek Yogurt', 'description': 'Plain Greek yogurt', 'price': 2.99, 'category_id': 2, 'sku': 'YOG001', 'quantity': 18},
            
            # Meat & Seafood
            {'name': 'Chicken Breast', 'description': 'Boneless chicken breast', 'price': 8.99, 'category_id': 3, 'sku': 'CHI001', 'quantity': 10},
            {'name': 'Salmon Fillet', 'description': 'Fresh salmon fillet', 'price': 12.99, 'category_id': 3, 'sku': 'SAL001', 'quantity': 8},
            {'name': 'Ground Beef', 'description': 'Lean ground beef', 'price': 6.99, 'category_id': 3, 'sku': 'BEE001', 'quantity': 15},
            
            # Bakery
            {'name': 'Whole Wheat Bread', 'description': 'Fresh whole wheat bread', 'price': 2.49, 'category_id': 4, 'sku': 'BRE001', 'quantity': 20},
            {'name': 'Croissants', 'description': 'Buttery croissants', 'price': 1.99, 'category_id': 4, 'sku': 'CRO001', 'quantity': 25},
            
            # Pantry Staples
            {'name': 'Basmati Rice', 'description': 'Premium basmati rice', 'price': 4.99, 'category_id': 5, 'sku': 'RIC001', 'quantity': 30},
            {'name': 'Pasta', 'description': 'Italian pasta', 'price': 1.99, 'category_id': 5, 'sku': 'PAS001', 'quantity': 40},
            {'name': 'Olive Oil', 'description': 'Extra virgin olive oil', 'price': 7.99, 'category_id': 5, 'sku': 'OIL001', 'quantity': 12},
            
            # Beverages
            {'name': 'Orange Juice', 'description': 'Fresh squeezed orange juice', 'price': 3.99, 'category_id': 6, 'sku': 'OJU001', 'quantity': 15},
            {'name': 'Sparkling Water', 'description': 'Natural sparkling water', 'price': 1.99, 'category_id': 6, 'sku': 'WAT001', 'quantity': 35}
        ]
        
        for prod_data in products_data:
            quantity = prod_data.pop('quantity')
            product = Product(**prod_data)
            db.session.add(product)
            db.session.flush()  # Get the product ID
            
            # Create inventory entry
            inventory = Inventory(product_id=product.id, quantity=quantity)
            db.session.add(inventory)
        
        db.session.commit()
        
        # Create sample orders
        orders_data = [
            {
                'customer_name': 'John Smith',
                'customer_email': 'john@example.com',
                'total_amount': 25.47,
                'status': 'completed',
                'items': [
                    {'product_id': 1, 'quantity': 2, 'price': 2.99},  # Bananas
                    {'product_id': 5, 'quantity': 1, 'price': 3.99},  # Milk
                    {'product_id': 11, 'quantity': 2, 'price': 2.49}, # Bread
                    {'product_id': 13, 'quantity': 1, 'price': 4.99}, # Rice
                    {'product_id': 16, 'quantity': 1, 'price': 3.99}  # Orange Juice
                ]
            },
            {
                'customer_name': 'Sarah Johnson',
                'customer_email': 'sarah@example.com',
                'total_amount': 18.97,
                'status': 'pending',
                'items': [
                    {'product_id': 2, 'quantity': 3, 'price': 3.49},  # Apples
                    {'product_id': 6, 'quantity': 1, 'price': 4.99},  # Cheese
                    {'product_id': 8, 'quantity': 1, 'price': 8.99}   # Chicken
                ]
            },
            {
                'customer_name': 'Mike Wilson',
                'customer_email': 'mike@example.com',
                'total_amount': 31.96,
                'status': 'completed',
                'items': [
                    {'product_id': 9, 'quantity': 2, 'price': 12.99}, # Salmon
                    {'product_id': 7, 'quantity': 3, 'price': 2.99},  # Yogurt
                    {'product_id': 15, 'quantity': 1, 'price': 7.99}  # Olive Oil
                ]
            }
        ]
        
        for order_data in orders_data:
            items = order_data.pop('items')
            order = Order(**order_data)
            db.session.add(order)
            db.session.flush()  # Get the order ID
            
            # Add order items
            for item_data in items:
                order_item = OrderItem(order_id=order.id, **item_data)
                db.session.add(order_item)
                
                # Update inventory
                inventory = Inventory.query.filter_by(product_id=item_data['product_id']).first()
                if inventory:
                    inventory.quantity -= item_data['quantity']
        
        db.session.commit()
        print("Sample data seeded successfully!")

if __name__ == '__main__':
    seed_data()
