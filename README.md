# Database Query Agent

A natural language to SQL agent that allows users to query databases using plain English. The agent converts natural language queries into SQL SELECT statements and executes them on your database, providing results in a user-friendly format.

## Features

- 🤖 **Natural Language Processing**: Convert plain English queries to SQL
- 🔒 **Read-Only Operations**: Only SELECT queries are allowed - data modification disabled
- 🛡️ **Security**: Built-in SQL validation and injection protection
- 📊 **Multiple Database Support**: Works with SQLite, PostgreSQL, MySQL, and more
- 🎨 **Beautiful CLI**: Rich terminal interface with formatted tables
- 🌐 **Web Interface**: Modern chat-like web UI with session history and question tracking
- 📈 **Question Analytics**: Track most frequently asked questions and top queries
- 🔐 **Confidential**: Database schema information is kept secure and not exposed

## Installation

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
   
   **Option A: Use the setup script (Recommended)**
   ```bash
   python setup.py
   ```
   
   **Option B: Create `.env` file manually**
   Create a `.env` file in the project root with:
   ```
   DATABASE_URL=sqlite:///example.db
   OPENAI_API_KEY=your_openai_api_key_here
   OPENAI_MODEL=gpt-4
   FLASK_SECRET_KEY=your-secret-key-for-sessions
   ```
   
   **Important**: Replace `your_openai_api_key_here` with your actual OpenAI API key.
   Get your API key from: https://platform.openai.com/api-keys

## Quick Start

### 1. Create Example Database (Optional)

To test the agent with sample data:

```bash
python setup_example_db.py
```

This creates an `example.db` SQLite database with sample users, products, and orders.

### 2. Run the Agent

You can use either the CLI or Web Interface:

**CLI Mode:**
```bash
python cli.py
```

**Web Interface:**
```bash
python app.py
```
Then open your browser and navigate to `http://localhost:5000`

### 3. Ask Questions

Once the agent is running, you can ask questions in natural language:

```
Enter your query: Show me all users
Enter your query: How many products are there?
Enter your query: What are the names of products with price greater than 100?
Enter your query: Show me all orders from users in New York
Enter your query: What is the total revenue?
```

## Usage Examples

### Using the Web Interface

The web interface provides a modern chat-like experience:

```bash
python app.py
```

Then open `http://localhost:5000` in your browser.

Features:
- 💬 Chat interface for natural language queries
- 📊 Top 10 most frequently asked questions
- 📜 Session history with query tracking
- 🔄 Quick question selection
- 🔒 Read-only operations (SELECT queries only)

### Using the CLI

```bash
python cli.py
```

Commands:
- Ask natural language questions about your database
- Type `help` for available commands
- Type `exit` to quit

**Note:** This system only performs read-only operations (SELECT queries). Data modification is not supported.

### Using as a Python Module

```python
from agent import DatabaseAgent

# Initialize agent
agent = DatabaseAgent(database_url="sqlite:///example.db")

# Query the database
result = agent.query("Show me all users")

if result['success']:
    print(f"SQL: {result['sql_query']}")
    print(f"Results: {result['results']}")
    print(f"Rows: {result['row_count']}")
else:
    print(f"Error: {result['error']}")

# Don't forget to close the connection
agent.close()
```

## Database Configuration

### SQLite
```
DATABASE_URL=sqlite:///path/to/database.db
```

### PostgreSQL
```
DATABASE_URL=postgresql://user:password@localhost/dbname
```

### MySQL
```
DATABASE_URL=mysql://user:password@localhost/dbname
```

## Project Structure

```
.
├── agent.py                 # Main agent class
├── app.py                   # Flask web application
├── cli.py                   # Command-line interface
├── config.py                # Configuration settings
├── database_manager.py      # Database connection and query execution
├── nl_to_sql_converter.py   # Natural language to SQL conversion
├── sql_validator.py         # SQL query validation and security
├── question_tracker.py      # Question frequency tracking
├── setup_example_db.py      # Example database setup script
├── example_usage.py         # Example usage script
├── requirements.txt         # Python dependencies
├── templates/               # HTML templates
│   └── index.html          # Web interface template
├── static/                  # Static files
│   ├── css/
│   │   └── style.css       # Styles for web interface
│   └── js/
│       └── chat.js         # JavaScript for chat functionality
└── README.md               # This file
```

## How It Works

1. **Schema Discovery**: The agent reads your database schema to understand available tables and columns
2. **Natural Language Processing**: Uses OpenAI's LLM to convert natural language queries to SQL
3. **Query Validation**: Validates the generated SQL to ensure it's safe and read-only
4. **Execution**: Executes the SQL query on your database
5. **Results Display**: Formats and displays results in a user-friendly table

## Security Features

**🔒 Read-Only Mode:**
- ✅ **Only SELECT queries are allowed** - All data modification operations are blocked
- ✅ **Dangerous SQL keywords are blocked** - DROP, DELETE, INSERT, UPDATE, ALTER, CREATE, TRUNCATE, etc.
- ✅ **SQL injection pattern detection** - Protects against malicious queries
- ✅ **Query validation before execution** - Double validation for safety
- ✅ **No schema exposure** - Database structure information is kept confidential

## Requirements

- Python 3.8+
- OpenAI API key
- Database (SQLite, PostgreSQL, MySQL, etc.)

## Limitations

- Only supports read-only operations (SELECT queries)
- Requires OpenAI API key (costs may apply)
- Query accuracy depends on LLM model and database schema clarity

## Troubleshooting

### "OPENAI_API_KEY not set" error
- Make sure you have created a `.env` file with your OpenAI API key
- Or set the environment variable directly: `export OPENAI_API_KEY=your_key`

### "Failed to connect to database" error
- Check your `DATABASE_URL` in the `.env` file
- Ensure the database file exists (for SQLite)
- Verify database credentials (for PostgreSQL/MySQL)

### "Only SELECT queries are allowed" error
- The agent only supports read operations for security
- Make sure your query is asking for data retrieval, not modification

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

