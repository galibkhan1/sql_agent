"""Script to create an example database for testing."""
import sqlite3
import os
from pathlib import Path


def create_example_database(db_path: str = "example.db"):
    """Create an example database with sample data.
    
    Args:
        db_path: Path to the database file
    """
    # Remove existing database if it exists
    if os.path.exists(db_path):
        os.remove(db_path)
        print(f"Removed existing database: {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute("""
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            age INTEGER,
            city TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Create products table
    cursor.execute("""
        CREATE TABLE products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            category TEXT,
            stock INTEGER DEFAULT 0,
            description TEXT
        )
    """)
    
    # Create orders table
    cursor.execute("""
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            total_price REAL NOT NULL,
            order_date TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    """)
    
    # Insert sample users
    users = [
        ('John Doe', 'john.doe@example.com', 30, 'New York'),
        ('Jane Smith', 'jane.smith@example.com', 25, 'Los Angeles'),
        ('Bob Johnson', 'bob.johnson@example.com', 35, 'Chicago'),
        ('Alice Williams', 'alice.williams@example.com', 28, 'San Francisco'),
        ('Charlie Brown', 'charlie.brown@example.com', 32, 'Boston'),
    ]
    cursor.executemany(
        "INSERT INTO users (name, email, age, city) VALUES (?, ?, ?, ?)",
        users
    )
    
    # Insert sample products
    products = [
        ('Laptop', 999.99, 'Electronics', 50, 'High-performance laptop'),
        ('Mouse', 29.99, 'Electronics', 200, 'Wireless mouse'),
        ('Keyboard', 79.99, 'Electronics', 150, 'Mechanical keyboard'),
        ('Monitor', 299.99, 'Electronics', 75, '27-inch 4K monitor'),
        ('Desk Chair', 199.99, 'Furniture', 30, 'Ergonomic office chair'),
        ('Coffee Maker', 89.99, 'Appliances', 40, 'Programmable coffee maker'),
    ]
    cursor.executemany(
        "INSERT INTO products (name, price, category, stock, description) VALUES (?, ?, ?, ?, ?)",
        products
    )
    
    # Insert sample orders
    orders = [
        (1, 1, 1, 999.99),
        (1, 2, 2, 59.98),
        (2, 3, 1, 79.99),
        (2, 4, 1, 299.99),
        (3, 1, 1, 999.99),
        (3, 5, 1, 199.99),
        (4, 6, 1, 89.99),
        (5, 2, 3, 89.97),
        (5, 3, 1, 79.99),
    ]
    cursor.executemany(
        "INSERT INTO orders (user_id, product_id, quantity, total_price) VALUES (?, ?, ?, ?)",
        orders
    )
    
    conn.commit()
    conn.close()
    
    print(f"\n✅ Example database created successfully: {db_path}")
    print("\nDatabase contains:")
    print("  - users table (5 users)")
    print("  - products table (6 products)")
    print("  - orders table (9 orders)")
    print("\nYou can now use the agent to query this database!")


if __name__ == "__main__":
    create_example_database()

