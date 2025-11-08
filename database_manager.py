"""Database connection and query execution manager."""
from typing import List, Dict, Any, Optional
from sqlalchemy import create_engine, text, inspect
from sqlalchemy.engine import Engine
from sqlalchemy.exc import SQLAlchemyError
import re
from config import Config


class DatabaseManager:
    """Manages database connections and executes read-only queries."""
    
    def __init__(self, database_url: Optional[str] = None):
        """Initialize database manager.
        
        Args:
            database_url: Database connection URL. If None, uses Config.DATABASE_URL
        """
        self.database_url = database_url or Config.DATABASE_URL
        self.engine: Optional[Engine] = None
        self._connect()
    
    def _connect(self):
        """Establish database connection."""
        try:
            self.engine = create_engine(self.database_url, echo=False)
            # Test connection
            with self.engine.connect() as conn:
                conn.execute(text("SELECT 1"))
        except SQLAlchemyError as e:
            raise ConnectionError(f"Failed to connect to database: {str(e)}")
    
    def is_select_query(self, query: str) -> bool:
        """Check if query is a SELECT statement (read-only).
        
        Args:
            query: SQL query string
            
        Returns:
            True if query is a SELECT statement, False otherwise
        """
        # Remove comments and normalize whitespace
        query_clean = re.sub(r'--.*?\n', '', query, flags=re.MULTILINE)
        query_clean = re.sub(r'/\*.*?\*/', '', query_clean, flags=re.DOTALL)
        query_clean = query_clean.strip()
        
        # Check if query starts with SELECT (case-insensitive)
        return query_clean.upper().startswith('SELECT')
    
    def get_schema(self) -> Dict[str, List[Dict[str, Any]]]:
        """Get database schema information.
        
        Returns:
            Dictionary with table names as keys and column information as values
        """
        if not self.engine:
            raise ConnectionError("Database not connected")
        
        inspector = inspect(self.engine)
        schema = {}
        
        try:
            tables = inspector.get_table_names()
            for table_name in tables:
                columns = inspector.get_columns(table_name)
                schema[table_name] = [
                    {
                        'name': col['name'],
                        'type': str(col['type']),
                        'nullable': col.get('nullable', True)
                    }
                    for col in columns
                ]
        except Exception as e:
            raise RuntimeError(f"Failed to retrieve schema: {str(e)}")
        
        return schema
    
    def execute_query(self, query: str) -> List[Dict[str, Any]]:
        """Execute a SELECT query and return results.
        
        Args:
            query: SQL SELECT query string
            
        Returns:
            List of dictionaries representing query results
            
        Raises:
            ValueError: If query is not a SELECT statement
            SQLAlchemyError: If query execution fails
        """
        if not self.is_select_query(query):
            raise ValueError(
                "Only SELECT queries are allowed. "
                "This agent supports read-only operations."
            )
        
        if not self.engine:
            raise ConnectionError("Database not connected")
        
        try:
            with self.engine.connect() as conn:
                result = conn.execute(text(query))
                columns = result.keys()
                rows = result.fetchall()
                
                # Convert rows to list of dictionaries
                return [dict(zip(columns, row)) for row in rows]
        except SQLAlchemyError as e:
            raise SQLAlchemyError(f"Query execution failed: {str(e)}")
    
    def close(self):
        """Close database connection."""
        if self.engine:
            self.engine.dispose()
            self.engine = None

