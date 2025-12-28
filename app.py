from flask import Flask, render_template, request, jsonify
import os
from typing import Dict, Any
from workout_recommender.recommender import PersonalizedRecommender

app = Flask(__name__)

# Initialize the recommender
recommender = PersonalizedRecommender()

@app.route('/')
def home():
    """Render the home page."""
    return render_template('index.html')

@app.route('/get_recommendations', methods=['POST'])
def get_recommendations():
    """Get personalized workout and diet recommendations."""
    try:
        # Get user data from the request
        user_data = request.get_json()
        
        # Validate required fields
        required_fields = ['age', 'gender', 'weight', 'height', 'fitness_level', 'goals']
        if not all(field in user_data for field in required_fields):
            return jsonify({
                'success': False,
                'error': 'Missing required fields. Please provide all user information.'
            }), 400
            
        # Convert data types
        try:
            user_data['age'] = int(user_data['age'])
            user_data['weight'] = float(user_data['weight'])
            user_data['height'] = int(user_data['height'])
        except (ValueError, TypeError) as e:
            return jsonify({
                'success': False,
                'error': 'Invalid data types. Age and height should be integers, weight should be a number.'
            }), 400
            
        # Get recommendations
        response = recommender.get_recommendations(user_data)
        
        if not response['success']:
            return jsonify(response), 400
            
        return jsonify(response)
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': f'An error occurred: {str(e)}'
        }), 500

if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    
    # Run the app
    app.run(debug=True, port=5000)
