"""Track question frequency and manage top questions."""
from collections import defaultdict
from typing import List, Dict, Tuple, Any
import json
import os
from datetime import datetime


class QuestionTracker:
    """Tracks question frequency and maintains top questions."""
    
    def __init__(self, storage_file: str = "question_stats.json"):
        """Initialize question tracker.
        
        Args:
            storage_file: File to persist question statistics
        """
        self.storage_file = storage_file
        self.question_counts = defaultdict(int)
        self.question_timestamps = defaultdict(list)
        self._load_stats()
    
    def _load_stats(self):
        """Load statistics from file."""
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, 'r') as f:
                    data = json.load(f)
                    self.question_counts = defaultdict(int, data.get('counts', {}))
                    self.question_timestamps = defaultdict(
                        list, 
                        {k: v for k, v in data.get('timestamps', {}).items()}
                    )
            except Exception as e:
                print(f"Warning: Could not load question statistics: {e}")
    
    def _save_stats(self):
        """Save statistics to file."""
        try:
            data = {
                'counts': dict(self.question_counts),
                'timestamps': {k: v for k, v in self.question_timestamps.items()}
            }
            with open(self.storage_file, 'w') as f:
                json.dump(data, f, indent=2)
        except Exception as e:
            print(f"Warning: Could not save question statistics: {e}")
    
    def add_question(self, question: str):
        """Add a question to tracking.
        
        Args:
            question: The natural language question
        """
        # Normalize question (lowercase, strip)
        normalized = question.strip().lower()
        if not normalized:
            return
        
        self.question_counts[normalized] += 1
        self.question_timestamps[normalized].append(datetime.now().isoformat())
        self._save_stats()
    
    def get_top_questions(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get top N most frequently asked questions.
        
        Args:
            limit: Number of top questions to return
            
        Returns:
            List of dictionaries with 'question' and 'count' keys
        """
        sorted_questions = sorted(
            self.question_counts.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        return [
            {
                'question': question,
                'count': count,
                'last_asked': self.question_timestamps.get(question, [])[-1] if self.question_timestamps.get(question) else None
            }
            for question, count in sorted_questions[:limit]
        ]
    
    def get_most_frequent_questions(self, limit: int = 10) -> List[str]:
        """Get list of most frequently asked questions (just the text).
        
        Args:
            limit: Number of questions to return
            
        Returns:
            List of question strings
        """
        top = self.get_top_questions(limit)
        return [q['question'] for q in top]
    
    def get_question_count(self, question: str) -> int:
        """Get count for a specific question.
        
        Args:
            question: The question to look up
            
        Returns:
            Count of how many times the question was asked
        """
        normalized = question.strip().lower()
        return self.question_counts.get(normalized, 0)

