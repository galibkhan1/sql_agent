# Quick Setup Checklist

Follow these steps to get your Database Query Agent working:

## ✅ Step-by-Step Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```
✓ All required packages installed

### 2. Configure Environment

**Option A: Use Setup Script (Easiest)**
```bash
python setup.py
```
This will guide you through the setup process.

**Option B: Create .env File Manually**
Create a `.env` file with:
```env
DATABASE_URL=sqlite:///example.db
OPENAI_API_KEY=your_actual_api_key_here
OPENAI_MODEL=gpt-4
FLASK_SECRET_KEY=your-secret-key
```

✓ `.env` file created
✓ OpenAI API key added (get from https://platform.openai.com/api-keys)
✓ Database URL configured

### 3. Set Up Database

**Option A: Use Example Database (For Testing)**
```bash
python setup_example_db.py
```

**Option B: Use Your Own Database**
- Make sure your database is accessible
- Update `DATABASE_URL` in `.env`

✓ Database ready

### 4. Test Configuration

**Test Database Connection:**
```python
python -c "from database_manager import DatabaseManager; db = DatabaseManager(); print('Connected!')"
```

**Test API Key:**
```python
python -c "from config import Config; print('API Key:', 'Set' if Config.OPENAI_API_KEY and Config.OPENAI_API_KEY != 'your_openai_api_key_here' else 'Not Set')"
```

✓ Database connection works
✓ API key is set

### 5. Run the Application

**Web Interface:**
```bash
python app.py
```
Then open: http://localhost:5000

**CLI Interface:**
```bash
python cli.py
```

✓ Application running

### 6. Test It!

Try asking:
- "Show me all users"
- "How many products are there?"
- "What are the names of products with price greater than 100?"

✓ Application works correctly

## 🔧 Common Issues

### ❌ "OPENAI_API_KEY not set"
- Check `.env` file exists
- Verify API key is set correctly
- No extra spaces around `=`

### ❌ "Failed to connect to database"
- Check `DATABASE_URL` in `.env`
- For SQLite: database file exists
- For PostgreSQL/MySQL: credentials correct

### ❌ "Module not found"
- Run: `pip install -r requirements.txt`
- Check Python environment

### ❌ "Port 5000 already in use"
- Stop other applications
- Or change port in `app.py`

## 📝 Required Information

Before starting, you need:
- [ ] Python 3.8+ installed
- [ ] OpenAI API key
- [ ] Database (SQLite file or database server)

## 🎯 What You'll Have

After setup:
- ✅ Working web interface at http://localhost:5000
- ✅ CLI interface for command-line usage
- ✅ Natural language to SQL conversion
- ✅ Query history and analytics
- ✅ Database schema viewer

## 📚 Need More Help?

- See `SETUP_GUIDE.md` for detailed instructions
- See `README.md` for full documentation
- Check error messages in console

---

**Ready to start?** Run `python setup.py` to begin!

