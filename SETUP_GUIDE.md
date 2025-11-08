# Setup Guide - Database Query Agent

This guide will help you set up the Database Query Agent to work perfectly.

## Prerequisites

- Python 3.8 or higher
- OpenAI API key
- A database (SQLite, PostgreSQL, MySQL, etc.)

## Step 1: Install Dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt
```

This will install:
- `openai` - For natural language to SQL conversion
- `sqlalchemy` - For database connectivity
- `python-dotenv` - For environment variable management
- `flask` - For web interface
- `flask-cors` - For CORS support
- `rich` - For CLI formatting
- `pydantic` - For data validation

## Step 2: Create Environment File

Create a `.env` file in the project root directory with the following content:

```env
# Database Configuration
DATABASE_URL=sqlite:///example.db

# OpenAI Configuration (REQUIRED)
OPENAI_API_KEY=your_openai_api_key_here

# Optional: OpenAI Model (default: gpt-4)
OPENAI_MODEL=gpt-4

# Optional: Database Type (default: sqlite)
DATABASE_TYPE=sqlite

# Flask Secret Key (for web interface sessions)
FLASK_SECRET_KEY=your-secret-key-change-this-in-production
```

### Important Notes:

1. **OPENAI_API_KEY**: Replace `your_openai_api_key_here` with your actual OpenAI API key
   - Get your API key from: https://platform.openai.com/api-keys
   - Format: `sk-...`

2. **DATABASE_URL**: 
   - For SQLite: `sqlite:///path/to/database.db`
   - For PostgreSQL: `postgresql://user:password@localhost/dbname`
   - For MySQL: `mysql://user:password@localhost/dbname`

3. **FLASK_SECRET_KEY**: 
   - Use a random string for production
   - This is used for session management in the web interface

## Step 3: Set Up Your Database

### Option A: Use Example Database (For Testing)

Create a test database with sample data:

```bash
python setup_example_db.py
```

This creates `example.db` with:
- Users table (5 users)
- Products table (6 products)
- Orders table (9 orders)

### Option B: Use Your Own Database

1. Make sure your database exists and is accessible
2. Update `DATABASE_URL` in `.env` file
3. The agent will automatically discover your database schema

## Step 4: Verify Configuration

Check that everything is set up correctly:

### Test Database Connection

```python
python -c "from database_manager import DatabaseManager; db = DatabaseManager(); print('Database connected!'); print(db.get_schema())"
```

### Test OpenAI API Key

```python
python -c "from config import Config; print('API Key:', 'Set' if Config.OPENAI_API_KEY else 'Not Set')"
```

## Step 5: Run the Application

### Option A: Web Interface (Recommended)

Start the Flask web server:

```bash
python app.py
```

Then open your browser and navigate to:
```
http://localhost:5000
```

### Option B: CLI Interface

Run the command-line interface:

```bash
python cli.py
```

## Step 6: Test the Application

### Test Queries (if using example database):

1. **"Show me all users"**
2. **"How many products are there?"**
3. **"What are the names of products with price greater than 100?"**
4. **"Show me all orders"**
5. **"What is the total revenue from all orders?"**

## Troubleshooting

### Issue: "OPENAI_API_KEY not set"

**Solution:**
- Make sure you created the `.env` file
- Check that `OPENAI_API_KEY` is set in the `.env` file
- Verify there are no extra spaces around the `=`
- Restart the application after modifying `.env`

### Issue: "Failed to connect to database"

**Solution:**
- Check that `DATABASE_URL` is correct in `.env`
- For SQLite: Make sure the database file exists
- For PostgreSQL/MySQL: Verify credentials and network connectivity
- Test database connection manually

### Issue: "Module not found"

**Solution:**
- Run: `pip install -r requirements.txt`
- Make sure you're using the correct Python environment
- Check that all dependencies are installed: `pip list`

### Issue: "Port 5000 already in use" (Web Interface)

**Solution:**
- Stop other applications using port 5000
- Or modify `app.py` to use a different port:
  ```python
  app.run(debug=True, host='0.0.0.0', port=5001)  # Change port
  ```

### Issue: "Query validation failed"

**Solution:**
- The agent only supports SELECT queries (read-only)
- Make sure your question is asking for data retrieval
- Check that table and column names exist in your database

### Issue: "Generated invalid SQL"

**Solution:**
- The AI might not understand your database schema
- Try rephrasing your question
- Check the database schema using the schema viewer
- Verify table and column names are correct

## Configuration Options

### Database Types Supported:

1. **SQLite** (Default)
   ```
   DATABASE_URL=sqlite:///path/to/database.db
   ```

2. **PostgreSQL**
   ```
   DATABASE_URL=postgresql://user:password@localhost/dbname
   ```

3. **MySQL**
   ```
   DATABASE_URL=mysql://user:password@localhost/dbname
   ```

### OpenAI Models:

- `gpt-4` (Default, recommended)
- `gpt-3.5-turbo` (Faster, cheaper, but less accurate)
- `gpt-4-turbo` (Better performance)

Change in `.env`:
```
OPENAI_MODEL=gpt-4-turbo
```

## Security Notes

1. **Never commit `.env` file** - It contains sensitive information
2. **Use strong FLASK_SECRET_KEY** - Generate a random string for production
3. **Read-only operations** - The agent only executes SELECT queries
4. **API Key Security** - Keep your OpenAI API key secure
5. **Database Access** - Use read-only database users when possible

## Production Deployment

For production deployment:

1. **Change FLASK_SECRET_KEY** to a secure random string
2. **Set debug=False** in `app.py`
3. **Use a production WSGI server** (e.g., Gunicorn, uWSGI)
4. **Set up proper database credentials**
5. **Configure HTTPS** for the web interface
6. **Set up environment variables** on your server
7. **Use a reverse proxy** (e.g., Nginx)

## Next Steps

After setup:

1. Test with sample queries
2. Explore the web interface features
3. Try different types of questions
4. Check the schema viewer
5. Review query history and top questions

## Support

If you encounter issues:

1. Check this setup guide
2. Review error messages in the console
3. Verify all configuration is correct
4. Test database and API connections separately
5. Check the README.md for more information

---

**You're all set!** Start the application and begin querying your database with natural language.

