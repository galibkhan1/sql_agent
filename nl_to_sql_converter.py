"""Natural language to SQL query converter using LLM."""
import re
from typing import Optional, Dict, List, Any
from openai import OpenAI
from config import Config
from database_manager import DatabaseManager
from sql_validator import SQLValidator


class NLToSQLConverter:
    """Converts natural language queries to SQL using LLM."""
    
    def __init__(self, database_manager: DatabaseManager):
        """Initialize converter.
        
        Args:
            database_manager: DatabaseManager instance to get schema information
        """
        if not Config.OPENAI_API_KEY:
            raise ValueError(
                "OPENAI_API_KEY not set in environment variables. "
                "Please set it in your .env file."
            )
        
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
        self.db_manager = database_manager
        self.schema = self._get_schema_description()
    
    def _get_schema_description(self) -> str:
        """Get database schema as a formatted string.
        
        Returns:
            Formatted schema description
        """
        try:
            schema = self.db_manager.get_schema()
            if not schema:
                return "Database has no tables."
            
            schema_description = "Database Schema:\n\n"
            for table_name, columns in schema.items():
                schema_description += f"Table: {table_name}\n"
                schema_description += "Columns:\n"
                for col in columns:
                    nullable = "nullable" if col['nullable'] else "not nullable"
                    schema_description += f"  - {col['name']} ({col['type']}, {nullable})\n"
                schema_description += "\n"
            
            return schema_description
        except Exception as e:
            return f"Error retrieving schema: {str(e)}"
    
    def _create_system_prompt(self) -> str:
        """Create system prompt for LLM.
        
        Returns:
            System prompt string
        """
        return f"""You are a SQL query generator. Your task is to convert natural language queries into valid SQL SELECT statements.

{self.schema}

IMPORTANT RULES:
1. Only generate SELECT queries (read-only operations)
2. Do not include any DROP, DELETE, INSERT, UPDATE, ALTER, CREATE, or TRUNCATE statements
3. Use proper SQL syntax for the database type
4. If the query is ambiguous or cannot be answered with the available schema, explain why
5. Return ONLY the SQL query, without any explanation or markdown formatting
6. Use table and column names exactly as they appear in the schema
7. If a query asks for something not in the database, return "ERROR: [explanation]"

Examples:
User: "Show me all users"
SQL: SELECT * FROM users

User: "How many orders are there?"
SQL: SELECT COUNT(*) AS order_count FROM orders

User: "What are the names of products with price greater than 100?"
SQL: SELECT name FROM products WHERE price > 100
"""
    
    def convert(self, natural_language_query: str) -> str:
        """Convert natural language query to SQL.
        
        Args:
            natural_language_query: User's natural language query
            
        Returns:
            SQL query string
            
        Raises:
            ValueError: If conversion fails or returns invalid SQL
        """
        system_prompt = self._create_system_prompt()
        
        try:
            response = self.client.chat.completions.create(
                model=Config.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": natural_language_query}
                ],
                temperature=0.1,  # Low temperature for more deterministic results
                max_tokens=500
            )
            
            sql_query = response.choices[0].message.content.strip()
            
            # Remove markdown code blocks if present
            sql_query = re.sub(r'```sql\n?', '', sql_query)
            sql_query = re.sub(r'```\n?', '', sql_query)
            sql_query = sql_query.strip()
            
            # Validate the generated SQL
            is_valid, error_message = SQLValidator.validate_query(sql_query)
            if not is_valid:
                raise ValueError(f"Generated invalid SQL: {error_message}\nSQL: {sql_query}")
            
            return sql_query
            
        except Exception as e:
            if "ERROR:" in str(e):
                raise ValueError(str(e))
            raise ValueError(f"Failed to convert query to SQL: {str(e)}")

