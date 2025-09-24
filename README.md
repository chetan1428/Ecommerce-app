# Mini E-Commerce Web Application

A full-featured Flask-based e-commerce web application with role-based access control, product management, and order processing.

## Features

### User Roles & Permissions
- **Customer**: Register/Login, Browse products, Place orders, View order history
- **Seller**: Login, Add/update products, Manage inventory

### Core Functionality
- User registration and authentication with password hashing
- Role-based access control
- Product catalog with search functionality
- Shopping cart and order placement
- Inventory management
- Order history and tracking

## Project Structure

```
ECOMMERCE_APP/
│── app.py                 # Main Flask application
│── requirements.txt       # Python dependencies
│── ecommerce.db          # SQLite database (auto-created)
│
├── routes/               # Route handlers
│   ├── users/
│   │   └── users.py      # User authentication & dashboard
│   ├── products/
│   │   └── products.py   # Product management
│   └── orders/
│       └── orders.py     # Order processing
│
└── templates/            # HTML templates
    ├── base.html         # Base template
    ├── index.html        # Home page
    ├── users/
    │   ├── register.html
    │   ├── login.html
    │   └── dashboard.html
    ├── products/
    │   ├── products.html
    │   ├── add_product.html
    │   ├── my_products.html
    │   └── update_product.html
    └── orders/
        ├── place_order.html
        └── orders.html
```

## Database Schema

### Users Table
- `user_id` (Primary Key, Auto-increment)
- `username` (Unique, Not Null)
- `password` (Hashed, Not Null)
- `email` (Unique, Not Null)
- `role` (Customer/Seller, Default: Customer)

### Products Table
- `product_id` (Primary Key, Auto-increment)
- `name` (Not Null)
- `price` (Real, Not Null)
- `stock` (Integer, Not Null)
- `seller_id` (Foreign Key to Users)

### Orders Table
- `order_id` (Primary Key, Auto-increment)
- `user_id` (Foreign Key to Users)
- `product_id` (Foreign Key to Products)
- `quantity` (Integer, Not Null)
- `order_date` (Timestamp, Auto-generated)

## Setup Instructions

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. **Clone or download the project**
   ```bash
   cd ECOMMERCE_APP
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Access the application**
   - Open your web browser
   - Navigate to `http://localhost:5000`

### Getting Started
Register as either a Customer or Seller to begin using the platform.

## Usage Guide

### For Customers
1. Register a new account with role "Customer"
2. Login to access the dashboard
3. Browse products in the Products section
4. Click "Order" on any available product
5. Specify quantity and place order
6. View order history in "My Orders"

### For Sellers
1. Register a new account with role "Seller"
2. Login to access the seller dashboard
3. Add new products using "Add Product"
4. Manage existing products in "My Products"
5. Update product details and stock levels



## Security Features

- Password hashing using SHA-256
- Session-based authentication
- Role-based access control
- SQL injection prevention with parameterized queries
- Input validation and sanitization

## Technical Details

### Backend
- **Framework**: Flask 2.3.3
- **Database**: SQLite (file-based, no server required)
- **Authentication**: Session-based with password hashing
- **Architecture**: Blueprint-based modular design

### Frontend
- **Templates**: Jinja2 templating engine
- **Styling**: Embedded CSS (easily replaceable)
- **JavaScript**: Minimal client-side scripting
- **Responsive**: Basic mobile-friendly design

## API Endpoints

### User Routes
- `GET/POST /register` - User registration
- `GET/POST /login` - User authentication
- `GET /logout` - User logout
- `GET /dashboard` - Role-based dashboard

### Product Routes
- `GET /products` - Browse all products (with search)
- `GET/POST /add_product` - Add new product (Seller only)
- `GET /my_products` - Manage user's products
- `GET/POST /update_product/<id>` - Update product details

### Order Routes
- `GET/POST /place_order/<product_id>` - Place new order
- `GET /my_orders` - View order history

## Future Improvements

### Short-term Enhancements
- [ ] Product categories and filtering
- [ ] Shopping cart (multiple items per order)
- [ ] Product images upload
- [ ] Email notifications
- [ ] Order status tracking
- [ ] Product reviews and ratings

### Medium-term Features
- [ ] Payment gateway integration
- [ ] Inventory alerts for low stock
- [ ] Sales analytics for sellers
- [ ] Advanced search with filters
- [ ] User profile management
- [ ] Wishlist functionality

### Long-term Scalability
- [ ] RESTful API development
- [ ] Database migration to PostgreSQL
- [ ] Redis caching implementation
- [ ] Microservices architecture
- [ ] Docker containerization
- [ ] Cloud deployment (AWS/Azure)

## Troubleshooting

### Common Issues

1. **Database not found**
   - The SQLite database is created automatically on first run
   - Ensure write permissions in the application directory

2. **Import errors**
   - Verify all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version compatibility

3. **Template not found**
   - Ensure the templates directory structure matches the project layout
   - Verify file paths in route handlers

4. **Session issues**
   - Clear browser cookies and cache
   - Restart the Flask application

### Development Mode
The application runs in debug mode by default, providing:
- Automatic reloading on code changes
- Detailed error messages
- Interactive debugger

For production deployment, set `debug=False` in `app.py`.

## Contributing

This is a learning project designed to demonstrate Flask web development concepts. Feel free to:
- Add new features
- Improve the UI/UX
- Enhance security measures
- Optimize database queries
- Add comprehensive testing

## License

This project is created for educational purposes. Feel free to use and modify as needed.

---

**Note**: This application is designed for learning and development purposes. For production use, additional security measures, error handling, and scalability considerations should be implemented.