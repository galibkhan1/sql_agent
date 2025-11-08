"""Example usage of the Database Agent."""
from agent import DatabaseAgent


def main():
    """Example of using the DatabaseAgent programmatically."""
    
    # Initialize the agent
    # You can specify a custom database URL or use the one from .env file
    agent = DatabaseAgent(database_url="sqlite:///example.db")
    
    # Example queries
    queries = [
        "Show me all users",
        "How many products are there?",
        "What are the names of products with price greater than 100?",
        "Show me all orders",
        "What is the total revenue from all orders?",
    ]
    
    print("=" * 60)
    print("Database Agent Example Usage")
    print("=" * 60)
    
    # Execute each query
    for query in queries:
        print(f"\nQuery: {query}")
        print("-" * 60)
        
        result = agent.query(query)
        
        if result['success']:
            print(f"SQL: {result['sql_query']}")
            print(f"Rows returned: {result['row_count']}")
            print("\nResults:")
            for row in result['results']:
                print(f"  {row}")
        else:
            print(f"Error: {result['error']}")
        
        print()
    
    # Get database schema
    print("=" * 60)
    print("Database Schema")
    print("=" * 60)
    schema = agent.get_schema()
    for table_name, columns in schema.items():
        print(f"\nTable: {table_name}")
        for col in columns:
            print(f"  - {col['name']}: {col['type']}")
    
    # Close the connection
    agent.close()
    print("\n" + "=" * 60)
    print("Done!")


if __name__ == "__main__":
    main()

