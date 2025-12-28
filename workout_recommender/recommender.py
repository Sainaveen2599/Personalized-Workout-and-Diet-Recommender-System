import random
from typing import Dict, List, Tuple, Union
import numpy as np
from .models import (
    WorkoutRecommendation, 
    DietRecommendation, 
    ModelPerformance,
    UserProfile,
    RecommendationResponse
)

class PersonalizedRecommender:
    """Recommends personalized workout and diet plans based on user profile."""
    
    def __init__(self):
        # Initialize with sample data
        self.workout_db = self._initialize_workout_db()
        self.diet_db = self._initialize_diet_db()
        
    def _initialize_workout_db(self) -> List[WorkoutRecommendation]:
        """Initialize the workout database with sample data."""
        return [
            {
                'workout': 'Full Body HIIT',
                'type': 'HIIT',
                'difficulty': 'intermediate',
                'duration': 30,
                'calories': 300,
                'muscle_group': 'full_body',
                'equipment': 'dumbbells, mat',
                'confidence': 0.85,
                'predicted_rating': 4.2
            },
            {
                'workout': 'Upper Body Strength',
                'type': 'Strength Training',
                'difficulty': 'beginner',
                'duration': 45,
                'calories': 250,
                'muscle_group': 'upper_body',
                'equipment': 'dumbbells, resistance bands',
                'confidence': 0.88,
                'predicted_rating': 4.5
            },
            {
                'workout': 'Lower Body Burn',
                'type': 'Strength Training',
                'difficulty': 'intermediate',
                'duration': 40,
                'calories': 320,
                'muscle_group': 'lower_body',
                'equipment': 'barbell, squat rack',
                'confidence': 0.82,
                'predicted_rating': 4.3
            },
            {
                'workout': 'Core Power',
                'type': 'Core Training',
                'difficulty': 'beginner',
                'duration': 25,
                'calories': 180,
                'muscle_group': 'core',
                'equipment': 'mat',
                'confidence': 0.9,
                'predicted_rating': 4.6
            },
            {
                'workout': 'Cardio Blast',
                'type': 'Cardio',
                'difficulty': 'advanced',
                'duration': 50,
                'calories': 500,
                'muscle_group': 'full_body',
                'equipment': 'treadmill, jump rope',
                'confidence': 0.87,
                'predicted_rating': 4.4
            },
            {
                'workout': 'Yoga Flow',
                'type': 'Flexibility',
                'difficulty': 'beginner',
                'duration': 60,
                'calories': 200,
                'muscle_group': 'full_body',
                'equipment': 'yoga mat',
                'confidence': 0.92,
                'predicted_rating': 4.7
            }
        ]
    
    def _initialize_diet_db(self) -> List[DietRecommendation]:
        """Initialize the diet database with sample data."""
        return [
            {
                'diet': 'Balanced Diet',
                'type': 'Balanced',
                'difficulty': 'easy',
                'calories': 2000,
                'protein_percentage': 30.0,
                'fat_percentage': 30.0,
                'carb_percentage': 40.0,
                'description': 'A balanced diet with all essential nutrients',
                'sample_meals': 'Oatmeal, Chicken Salad, Fish with vegetables',
                'confidence': 0.9,
                'predicted_rating': 4.5
            },
            # Add more diet plans
        ]
    
    def get_recommendations(self, user_profile: UserProfile) -> RecommendationResponse:
        """
        Get personalized workout and diet recommendations.
        
        Args:
            user_profile: Dictionary containing user profile information
            
        Returns:
            Dictionary containing workout and diet recommendations
        """
        try:
            # Filter workouts based on user profile
            workout_recs = self._get_workout_recommendations(user_profile)
            
            # Get diet recommendations
            diet_recs = self._get_diet_recommendations(user_profile)
            
            # Simulate model performance metrics (in a real app, these would come from your ML model)
            model_performance = self._get_model_performance()
            
            return {
                'success': True,
                'recommendations': {
                    'workout_recommendations': workout_recs,
                    'diet_recommendations': diet_recs
                },
                'model_performance': model_performance
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    def _get_workout_recommendations(self, user_profile: UserProfile) -> List[WorkoutRecommendation]:
        """Get workout recommendations based on user profile."""
        # Filter workouts based on fitness level and goals
        filtered_workouts = [
            w for w in self.workout_db 
            if w['difficulty'] == user_profile['fitness_level']
        ]
        
        # If no workouts match the exact fitness level, return some default workouts
        if not filtered_workouts:
            filtered_workouts = self.workout_db
            
        # Ensure we have enough sample data
        sample_workouts = random.sample(filtered_workouts, min(3, len(filtered_workouts)))
        
        # Format the workouts to match the frontend expectations
        formatted_workouts = []
        for workout in sample_workouts:
            formatted_workout = {
                'workout': workout['workout'],
                'type': workout['type'],
                'difficulty': workout['difficulty'],
                'duration': workout['duration'],
                'calories': workout['calories'],
                'muscle_group': workout.get('muscle_group', 'full_body'),
                'equipment': workout.get('equipment', 'None'),
                'confidence': workout.get('confidence', 0.8),
                'predicted_rating': workout.get('predicted_rating', 4.0)
            }
            formatted_workouts.append(formatted_workout)
            
        return formatted_workouts
    
    def _get_diet_recommendations(self, user_profile: UserProfile) -> List[DietRecommendation]:
        """Get diet recommendations based on user profile."""
        # Calculate daily calorie needs (simplified)
        bmr = self._calculate_bmr(
            weight=user_profile['weight'],
            height=user_profile['height'],
            age=user_profile['age'],
            gender=user_profile['gender']
        )
        
        # Adjust calories based on goal
        if user_profile['goals'] == 'weight_loss':
            target_calories = bmr * 0.85  # 15% calorie deficit
        elif user_profile['goals'] == 'muscle_gain':
            target_calories = bmr * 1.15  # 15% calorie surplus
        else:
            target_calories = bmr
        
        # Filter diets based on target calories and goals
        filtered_diets = [
            d for d in self.diet_db 
            if abs(d['calories'] - target_calories) < 300
        ]
        
        return random.sample(filtered_diets, min(3, len(filtered_diets)))
    
    def _calculate_bmr(self, weight: float, height: int, age: int, gender: str) -> float:
        """Calculate Basal Metabolic Rate (BMR) using Mifflin-St Jeor Equation."""
        if gender.lower() == 'male':
            return 10 * weight + 6.25 * height - 5 * age + 5
        else:  # female
            return 10 * weight + 6.25 * height - 5 * age - 161
    
    def _get_model_performance(self) -> ModelPerformance:
        """Get model performance metrics."""
        # In a real app, these would come from your model evaluation
        return {
            'workout_accuracy': 0.87,
            'workout_precision': 0.85,
            'diet_accuracy': 0.82,
            'diet_precision': 0.81
        }
