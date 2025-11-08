"""Main database agent that orchestrates natural language to SQL conversion and execution."""
from typing import List, Dict, Any, Optional
from database_manager import DatabaseManager
from nl_to_sql_converter import NLToSQLConverter
from sql_validator import SQLValidator
from config import Config


class DatabaseAgent:
    """Main agent for natural language database queries."""
    
    def __init__(self, database_url: Optional[str] = None):
        """Initialize the database agent.
        
        Args:
            database_url: Optional database URL. If None, uses Config.DATABASE_URL
        """
        self.db_manager = DatabaseManager(database_url)
        self.converter = NLToSQLConverter(self.db_manager)
        self.validator = SQLValidator()
    
    def query(self, natural_language_query: str) -> Dict[str, Any]:
        """Process a natural language query and return results.
        
        Args:
            natural_language_query: User's query in natural language
            
        Returns:
            Dictionary containing:
                - success: bool
                - sql_query: str (if successful)
                - results: List[Dict] (if successful)
                - error: str (if failed)
        """
        try:
            # Convert natural language to SQL
            sql_query = self.converter.convert(natural_language_query)
            
            # Double-check validation (safety measure)
            is_valid, error_message = self.validator.validate_query(sql_query)
            if not is_valid:
                return {
                    'success': False,
                    'error': f'Query validation failed: {error_message}',
                    'sql_query': sql_query
                }
            
            # Execute the query
            results = self.db_manager.execute_query(sql_query)
            
            return {
                'success': True,
                'sql_query': sql_query,
                'results': results,
                'row_count': len(results)
            }
            
        except ValueError as e:
            return {
                'success': False,
                'error': str(e)
            }
        except Exception as e:
            return {
                'success': False,
                'error': f'Unexpected error: {str(e)}'
            }
    
    def get_schema(self) -> Dict[str, List[Dict[str, Any]]]:
        """Get database schema.
        
        Returns:
            Dictionary with table names as keys and column information as values
        """
        return self.db_manager.get_schema()
    
    def close(self):
        """Close database connection."""
        self.db_manager.close()

