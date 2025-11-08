"""Quick setup script to help users configure the application."""
import os
import secrets

def create_env_file():
    """Create .env file with user input."""
    print("=" * 60)
    print("Database Query Agent - Setup")
    print("=" * 60)
    print()
    
    # Check if .env already exists
    if os.path.exists(".env"):
        response = input(".env file already exists. Overwrite? (y/n): ").strip().lower()
        if response != 'y':
            print("Setup cancelled.")
            return
    
    print("Please provide the following information:")
    print()
    
    # Database URL
    print("1. Database Configuration")
    db_type = input("   Database type (sqlite/postgresql/mysql) [sqlite]: ").strip().lower() or "sqlite"
    
    if db_type == "sqlite":
        db_path = input("   Database file path [example.db]: ").strip() or "example.db"
        database_url = f"sqlite:///{db_path}"
    elif db_type == "postgresql":
        user = input("   PostgreSQL username: ").strip()
        password = input("   PostgreSQL password: ").strip()
        host = input("   Host [localhost]: ").strip() or "localhost"
        dbname = input("   Database name: ").strip()
        database_url = f"postgresql://{user}:{password}@{host}/{dbname}"
    elif db_type == "mysql":
        user = input("   MySQL username: ").strip()
        password = input("   MySQL password: ").strip()
        host = input("   Host [localhost]: ").strip() or "localhost"
        dbname = input("   Database name: ").strip()
        database_url = f"mysql://{user}:{password}@{host}/{dbname}"
    else:
        print("   Invalid database type. Using SQLite.")
        database_url = "sqlite:///example.db"
    
    print()
    
    # OpenAI API Key
    print("2. OpenAI Configuration")
    print("   Get your API key from: https://platform.openai.com/api-keys")
    api_key = input("   OpenAI API Key (required): ").strip()
    if not api_key:
        print("   WARNING: API key is required for the agent to work!")
        api_key = "your_openai_api_key_here"
    
    model = input("   OpenAI Model [gpt-4]: ").strip() or "gpt-4"
    
    print()
    
    # Flask Secret Key
    print("3. Web Interface Configuration")
    generate_secret = input("   Generate random secret key? (y/n) [y]: ").strip().lower() or "y"
    if generate_secret == 'y':
        secret_key = secrets.token_urlsafe(32)
        print(f"   Generated secret key: {secret_key[:20]}...")
    else:
        secret_key = input("   Flask Secret Key: ").strip() or "change-this-in-production"
    
    print()
    
    # Create .env file
    env_content = f"""# Database Configuration
DATABASE_URL={database_url}
DATABASE_TYPE={db_type}

# OpenAI Configuration
OPENAI_API_KEY={api_key}
OPENAI_MODEL={model}

# Flask Secret Key (for web interface sessions)
FLASK_SECRET_KEY={secret_key}
"""
    
    try:
        with open(".env", "w", encoding="utf-8") as f:
            f.write(env_content)
        print("=" * 60)
        print("✓ .env file created successfully!")
        print("=" * 60)
        print()
        print("Next steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        if db_type == "sqlite" and not os.path.exists(db_path):
            print(f"2. Create database: python setup_example_db.py (optional)")
        print("3. Start web interface: python app.py")
        print("   Or start CLI: python cli.py")
        print()
    except Exception as e:
        print(f"Error creating .env file: {e}")

if __name__ == "__main__":
    create_env_file()

