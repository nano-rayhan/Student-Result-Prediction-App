from pydantic import BaseModel, Field
from typing import Literal

class StudentInput(BaseModel):
    age: int = Field(..., ge=5, le=100)
    
    gender: Literal['Male', 'Female', 'Other']
    
    study_hours: float = Field(..., ge=0, le=24)
    attendance: float = Field(..., ge=0, le=100)
    sleep_hours: float = Field(..., ge=0, le=24)
    
    assignments_completed: int = Field(..., ge=0)
    practice_tests_taken: int = Field(..., ge=0)
    group_study_hours: float = Field(..., ge=0)
    
    notes_quality_score: float = Field(..., ge=0, le=10)
    time_management_score: float = Field(..., ge=0, le=10)
    motivation_level: float = Field(..., ge=0, le=10)
    mental_health_score: float = Field(..., ge=0, le=10)
    
    screen_time: float = Field(..., ge=0, le=24)
    social_media_hours: float = Field(..., ge=0, le=24)

    # ✅ Categorical Columns
    family_income: Literal['Medium', 'Low', 'High']
    parent_education: Literal['Master', 'High School', 'Bachelor', 'PhD']
    internet_access: Literal['Yes', 'No']
    device_type: Literal['Mobile', 'Laptop', 'Tablet']
    school_type: Literal['Private', 'Public']
    extracurriculars: Literal['Coding Club', 'Music', 'Debate', 'Sports', 'Arts']