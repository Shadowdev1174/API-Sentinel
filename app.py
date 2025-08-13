import os
import json
import random
from flask import Flask, jsonify, abort

# This assumes your JSON files are in the same directory as this app.py file.
QUESTIONS_DIRECTORY = "."

app = Flask(__name__)

def load_questions_for_quest(quest_id):
    """
    Loads question data from a JSON file based on the quest ID.
    The filename is expected to be in the format 'quest<quest_id>.json'.
    
    Args:
        quest_id (int): The ID of the quest.
        
    Returns:
        list: A list of question objects.
    """
    file_path = os.path.join(QUESTIONS_DIRECTORY, f"quest{quest_id}.json")
    
    # Check if the file exists.
    if not os.path.exists(file_path):
        return None
    
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except (IOError, json.JSONDecodeError) as e:
        print(f"Error loading JSON file for quest {quest_id}: {e}")
        return None

@app.route('/api/questions/<int:quest_id>', methods=['GET'])
def get_random_question(quest_id):
    """
    API endpoint to get a single random question for a given quest ID.
    The API expects the quest ID as an integer in the URL.
    
    Example usage:
    - GET /api/questions/1 (for quest 1)
    - GET /api/questions/2 (for quest 2)
    
    The API will select one random question from the list of questions
    and return it as a JSON object.
    """
    # Load all questions for the specified quest.
    all_questions = load_questions_for_quest(quest_id)
    
    # If the file doesn't exist or data is invalid, return a 404 error.
    if all_questions is None:
        abort(404, description=f"Quest ID {quest_id} not found or data is invalid.")
        
    # Check if the data structure is a list and not empty.
    if not isinstance(all_questions, list) or not all_questions:
        abort(500, description="Invalid or empty question data format.")
        
    # Randomly select a single question from the list.
    random_question = random.choice(all_questions)

    # Return the selected question as a JSON response.
    return jsonify(random_question)

if __name__ == '__main__':
    # This will start the development server.
    app.run(debug=True, port=5000)
