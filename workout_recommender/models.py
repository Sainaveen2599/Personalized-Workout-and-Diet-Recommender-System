from typing import List, Dict
from typing_extensions import TypedDict

class Recommendation(TypedDict):
    name: str
    type: str
    difficulty: str
    calories: float
    confidence: float
    predicted_rating: float

class WorkoutRecommendation(Recommendation):
    workout: str
    duration: int
    muscle_group: str
    equipment: str

class DietRecommendation(Recommendation):
    diet: str
    protein_percentage: float
    fat_percentage: float
    carb_percentage: float
    description: str
    sample_meals: str

class ModelPerformance(TypedDict):
    workout_accuracy: float
    workout_precision: float
    diet_accuracy: float
    diet_precision: float

class UserProfile(TypedDict):
    age: int
    gender: str
    weight: float
    height: int
    fitness_level: str
    goals: str

class RecommendationResponse(TypedDict):
    success: bool
    recommendations: Dict[str, List[Recommendation]]
    model_performance: ModelPerformance
