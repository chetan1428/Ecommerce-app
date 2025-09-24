#!/usr/bin/env python3
"""
Demo script to showcase the animated E-Commerce application
"""

import webbrowser
import time
import os
from app import app, init_db

def main():
    """Run the animated E-Commerce demo"""
    print("🎨 Starting Animated E-Commerce Demo...")
    print("=" * 50)
    
    # Initialize database
    print("📊 Initializing database...")
    init_db()
    
    # Add some demo data
    add_demo_data()
    
    print("✨ Features showcased:")
    print("  • Animated gradient backgrounds")
    print("  • Floating particles")
    print("  • Smooth hover effects")
    print("  • Scroll-based animations")
    print("  • Interactive buttons with ripple effects")
    print("  • Magnetic button effects")
    print("  • Typing animations")
    print("  • Glowing borders and neon effects")
    print("  • Morphing shapes")
    print("  • Staggered animations")
    print("  • Loading animations")
    print("  • Page transitions")
    
    print("\n🚀 Starting server...")
    print("🌐 Opening browser to showcase animations...")
    
    # Open browser after a short delay
    def open_browser():
        time.sleep(1.5)
        webbrowser.open('http://localhost:5000')
    
    import threading
    threading.Thread(target=open_browser).start()
    
    print("\n" + "=" * 50)
    print("🎯 Demo Instructions:")
    print("1. Watch the animated background and floating particles")
    print("2. Hover over buttons to see magnetic effects")
    print("3. Click buttons for ripple animations")
    print("4. Scroll to see elements animate in")
    print("5. Navigate between pages for smooth transitions")
    print("6. Try the search functionality with animations")
    print("7. Register as Customer or Seller to see role-specific features")
    print("=" * 50)
    
    try:
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Demo ended. Thanks for watching!")

def add_demo_data():
    """Add some demo products for better showcase"""
    import sqlite3
    
    try:
        conn = sqlite3.connect('ecommerce.db')
        cursor = conn.cursor()
        
        # Add a demo seller
        cursor.execute('''
            INSERT OR IGNORE INTO users (username, password, email, role)
            VALUES (?, ?, ?, ?)
        ''', ('demo_seller', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', 'seller@demo.com', 'Seller'))
        
        # Get seller ID
        cursor.execute('SELECT user_id FROM users WHERE username = ?', ('demo_seller',))
        seller_result = cursor.fetchone()
        
        if seller_result:
            seller_id = seller_result[0]
            
            # Add demo products
            demo_products = [
                ('Wireless Headphones', 99.99, 15, seller_id),
                ('Smart Watch', 199.99, 8, seller_id),
                ('Laptop Stand', 49.99, 25, seller_id),
                ('USB-C Cable', 19.99, 50, seller_id),
                ('Bluetooth Speaker', 79.99, 12, seller_id),
                ('Phone Case', 24.99, 30, seller_id),
                ('Wireless Charger', 39.99, 20, seller_id),
                ('Gaming Mouse', 69.99, 18, seller_id),
            ]
            
            for product in demo_products:
                cursor.execute('''
                    INSERT OR IGNORE INTO products (name, price, stock, seller_id)
                    VALUES (?, ?, ?, ?)
                ''', product)
        
        conn.commit()
        conn.close()
        print("✅ Demo data added successfully!")
        
    except Exception as e:
        print(f"⚠️  Could not add demo data: {e}")

if __name__ == '__main__':
    main()