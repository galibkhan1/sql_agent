"""Flask web application for the database query agent."""
from flask import Flask, render_template, request, jsonify, session
from flask_cors import CORS
from agent import DatabaseAgent
from question_tracker import QuestionTracker
from config import Config
import uuid
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = os.getenv('FLASK_SECRET_KEY', 'your-secret-key-change-this-in-production')
CORS(app)

# Initialize agent and tracker
agent = None
question_tracker = QuestionTracker()

# In-memory session storage (for history)
# In production, use Redis or a database
session_histories = {}


def get_agent():
    """Get or create database agent instance."""
    global agent
    if agent is None:
        try:
            agent = DatabaseAgent()
        except Exception as e:
            print(f"Error initializing agent: {e}")
            raise ConnectionError(f"Failed to initialize database agent: {str(e)}")
    return agent


# Try to initialize agent on startup
try:
    get_agent()
    print("✓ Database agent initialized successfully")
except Exception as e:
    print(f"⚠ Warning: Could not initialize agent on startup: {e}")
    print("  The agent will be initialized on first request.")


def get_session_id():
    """Get or create session ID."""
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
    return session['session_id']


def get_session_history(session_id: str) -> list:
    """Get query history for a session."""
    if session_id not in session_histories:
        session_histories[session_id] = []
    return session_histories[session_id]


def add_to_history(session_id: str, query: str, response: dict):
    """Add query and response to session history."""
    history = get_session_history(session_id)
    history.append({
        'query': query,
        'response': response,
        'timestamp': datetime.now().isoformat()
    })


@app.route('/')
def index():
    """Render the main chat interface."""
    return render_template('index.html')


@app.route('/api/query', methods=['POST'])
def query():
    """Handle natural language query."""
    try:
        data = request.get_json()
        query_text = data.get('query', '').strip()
        
        if not query_text:
            return jsonify({
                'success': False,
                'error': 'Query cannot be empty'
            }), 400
        
        # Get agent
        db_agent = get_agent()
        
        # Track question
        question_tracker.add_question(query_text)
        
        # Execute query
        result = db_agent.query(query_text)
        
        # Add to session history
        session_id = get_session_id()
        add_to_history(session_id, query_text, result)
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'Server error: {str(e)}'
        }), 500


@app.route('/api/history', methods=['GET'])
def get_history():
    """Get query history for current session."""
    try:
        session_id = get_session_id()
        history = get_session_history(session_id)
        return jsonify({
            'success': True,
            'history': history
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/history/clear', methods=['POST'])
def clear_history():
    """Clear query history for current session."""
    try:
        session_id = get_session_id()
        session_histories[session_id] = []
        return jsonify({
            'success': True,
            'message': 'History cleared'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/top-questions', methods=['GET'])
def get_top_questions():
    """Get top 10 most frequently asked questions."""
    try:
        limit = request.args.get('limit', 10, type=int)
        top_questions = question_tracker.get_top_questions(limit)
        return jsonify({
            'success': True,
            'questions': top_questions
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/frequent-questions', methods=['GET'])
def get_frequent_questions():
    """Get list of most frequently asked questions (for quick selection)."""
    try:
        limit = request.args.get('limit', 10, type=int)
        questions = question_tracker.get_most_frequent_questions(limit)
        return jsonify({
            'success': True,
            'questions': questions
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/health', methods=['GET'])
def health():
    """Health check endpoint."""
    try:
        db_agent = get_agent()
        return jsonify({
            'success': True,
            'status': 'healthy'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    
    app.run(debug=True, host='0.0.0.0', port=5000)

