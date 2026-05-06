from fastapi import FastAPI
from fastapi.responses import JSONResponse
import pandas as pd
from schema.user_input import StudentInput
from model.predict import predict_out

app = FastAPI()

@app.post('/predict')
def predicted(data : StudentInput):

    user_input = pd.DataFrame([{
        'age': data.age,
        'gender': data.gender,
        'study_hours': data.study_hours,
        'attendance': data.attendance,
        'sleep_hours': data.sleep_hours,
    
        'assignments_completed': data.assignments_completed,
        'practice_tests_taken': data.practice_tests_taken,
        'group_study_hours': data.group_study_hours,
    
        'notes_quality_score': data.notes_quality_score,
        'time_management_score': data.time_management_score,
        'motivation_level': data.motivation_level,
        'mental_health_score': data.mental_health_score,
    
        'screen_time': data.screen_time,
        'social_media_hours': data.social_media_hours,
    
        'family_income': data.family_income,
        'parent_education': data.parent_education,
        'internet_access': data.internet_access,
        'device_type': data.device_type,
        'school_type': data.school_type,
        'extracurriculars': data.extracurriculars

    }])

    return JSONResponse(status_code=200, content=predict_out(user_input))