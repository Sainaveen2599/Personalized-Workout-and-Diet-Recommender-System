"""
Personalized Workout and Diet Recommender System.

This package provides functionality for recommending personalized workout and diet plans
based on user profile and fitness goals.
"""

__version__ = '0.1.0'

# Import key components for easier access
from .models import (
    WorkoutRecommendation,
    DietRecommendation,
    ModelPerformance,
    UserProfile,
    RecommendationResponse
)

from .recommender import PersonalizedRecommender

__all__ = [
    'PersonalizedRecommender',
    'WorkoutRecommendation',
    'DietRecommendation',
    'ModelPerformance',
    'UserProfile',
    'RecommendationResponse'
]
