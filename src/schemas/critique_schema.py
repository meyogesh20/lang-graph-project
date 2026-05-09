from pydantic import BaseModel

class CritiqueResponse(BaseModel):
    
    correctness_score: int
    clarity_score: int
    improvement_suggestion: str

