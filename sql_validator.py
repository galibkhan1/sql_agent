"""SQL query validator for security and safety."""
import re
from typing import Tuple


class SQLValidator:
    """Validates SQL queries for security and correctness."""
    
    # Dangerous SQL keywords that should not appear in queries
    DANGEROUS_KEYWORDS = [
        'DROP', 'DELETE', 'INSERT', 'UPDATE', 'ALTER', 'CREATE',
        'TRUNCATE', 'GRANT', 'REVOKE', 'EXEC', 'EXECUTE', 'CALL'
    ]
    
    @staticmethod
    def validate_query(query: str) -> Tuple[bool, str]:
        """Validate SQL query for safety.
        
        Args:
            query: SQL query string to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if not query or not query.strip():
            return False, "Query is empty"
        
        # Remove comments
        query_clean = re.sub(r'--.*?\n', '', query, flags=re.MULTILINE)
        query_clean = re.sub(r'/\*.*?\*/', '', query_clean, flags=re.DOTALL)
        query_clean = query_clean.strip()
        
        # Check if it's a SELECT query
        if not query_clean.upper().startswith('SELECT'):
            return False, "Only SELECT queries are allowed"
        
        # Check for dangerous keywords (case-insensitive)
        query_upper = query_clean.upper()
        for keyword in SQLValidator.DANGEROUS_KEYWORDS:
            # Use word boundaries to avoid false positives
            pattern = r'\b' + re.escape(keyword) + r'\b'
            if re.search(pattern, query_upper):
                return False, f"Dangerous keyword '{keyword}' is not allowed"
        
        # Check for SQL injection patterns
        suspicious_patterns = [
            r';\s*(DROP|DELETE|INSERT|UPDATE|ALTER|CREATE|TRUNCATE)',
            r'UNION.*SELECT',
            r'EXEC\s*\(',
            r'EXECUTE\s*\(',
        ]
        
        for pattern in suspicious_patterns:
            if re.search(pattern, query_upper, re.IGNORECASE):
                return False, "Suspicious SQL pattern detected"
        
        return True, ""
    
    @staticmethod
    def sanitize_query(query: str) -> str:
        """Remove comments and normalize whitespace.
        
        Args:
            query: SQL query string
            
        Returns:
            Sanitized query string
        """
        # Remove SQL comments
        query = re.sub(r'--.*?\n', '', query, flags=re.MULTILINE)
        query = re.sub(r'/\*.*?\*/', '', query, flags=re.DOTALL)
        
        # Normalize whitespace
        query = ' '.join(query.split())
        
        return query.strip()

