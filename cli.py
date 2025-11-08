"""Command-line interface for the database agent."""
import sys
from typing import Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt
from agent import DatabaseAgent
from config import Config

console = Console()


def print_results(results: dict):
    """Print query results in a formatted table.
    
    Args:
        results: Dictionary containing query results
    """
    if not results.get('success'):
        console.print(f"[red]Error:[/red] {results.get('error', 'Unknown error')}")
        return
    
    sql_query = results.get('sql_query', '')
    query_results = results.get('results', [])
    row_count = results.get('row_count', 0)
    
    # Print SQL query
    console.print(Panel(f"[cyan]{sql_query}[/cyan]", title="Generated SQL", border_style="blue"))
    
    if not query_results:
        console.print("[yellow]No results found.[/yellow]")
        return
    
    # Create table
    table = Table(show_header=True, header_style="bold magenta")
    
    # Add columns
    for key in query_results[0].keys():
        table.add_column(str(key))
    
    # Add rows
    for row in query_results:
        table.add_row(*[str(value) for value in row.values()])
    
    console.print(table)
    console.print(f"\n[green]Found {row_count} row(s)[/green]")


def print_schema(agent: DatabaseAgent):
    """Print database schema.
    
    Args:
        agent: DatabaseAgent instance
    """
    try:
        schema = agent.get_schema()
        if not schema:
            console.print("[yellow]Database has no tables.[/yellow]")
            return
        
        console.print("\n[bold cyan]Database Schema:[/bold cyan]\n")
        for table_name, columns in schema.items():
            table = Table(title=f"Table: {table_name}", show_header=True, header_style="bold green")
            table.add_column("Column", style="cyan")
            table.add_column("Type", style="yellow")
            table.add_column("Nullable", style="magenta")
            
            for col in columns:
                table.add_row(
                    col['name'],
                    str(col['type']),
                    "Yes" if col['nullable'] else "No"
                )
            
            console.print(table)
            console.print()
    except Exception as e:
        console.print(f"[red]Error retrieving schema:[/red] {str(e)}")


def main():
    """Main CLI entry point."""
    console.print("[bold blue]Database Query Agent[/bold blue]")
    console.print("[yellow]🔒 Read-Only Mode: Only SELECT queries are allowed[/yellow]")
    console.print("Type 'help' for commands, 'exit' to quit\n")
    
    try:
        agent = DatabaseAgent()
    except Exception as e:
        console.print(f"[red]Failed to initialize agent:[/red] {str(e)}")
        console.print("\n[yellow]Make sure you have:[/yellow]")
        console.print("1. Set DATABASE_URL in your .env file")
        console.print("2. Set OPENAI_API_KEY in your .env file")
        console.print("3. Installed all dependencies (pip install -r requirements.txt)")
        sys.exit(1)
    
    while True:
        try:
            query = Prompt.ask("\n[bold cyan]Enter your query[/bold cyan]")
            
            if query.lower() in ['exit', 'quit', 'q']:
                console.print("[yellow]Goodbye![/yellow]")
                break
            elif query.lower() == 'help':
                console.print("\n[bold]Available commands:[/bold]")
                console.print("  - Ask a natural language question about your database")
                console.print("  - 'exit' or 'quit' - Exit the program")
                console.print("\n[yellow]Note: This system only performs read-only operations (SELECT queries)[/yellow]")
                continue
            elif not query.strip():
                continue
            
            # Process query
            console.print("\n[yellow]Processing query...[/yellow]")
            results = agent.query(query)
            print_results(results)
            
        except KeyboardInterrupt:
            console.print("\n[yellow]Goodbye![/yellow]")
            break
        except EOFError:
            console.print("\n[yellow]Goodbye![/yellow]")
            break
        except Exception as e:
            console.print(f"[red]Unexpected error:[/red] {str(e)}")
    
    agent.close()


if __name__ == "__main__":
    main()

