import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder, OrdinalEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error


df = pd.read_csv("student_performance_prediction_dataset-2.csv")


df.drop(columns=['student_id','grade_category','previous_grade','pass_fail'], inplace=True)

num_features = df.select_dtypes(include=['int64', 'float64']).columns.drop('final_grade')
cat_features = df.select_dtypes(include=['object']).columns

ohe_cat = ['gender','family_income','device_type','extracurriculars']
ordinal_cat = ['parent_education','school_type']
label_cat = ['internet_access']


parents_education_order = [ 'High School', 'Bachelor','Master', 'PhD']
school_type_order = ['Public', 'Private']
internet_access_order = ['No', 'Yes']
pass_fail_order = ['Fail', 'Pass']


num_transformer = Pipeline(
    steps=[
        ('imputer', SimpleImputer(strategy='median')),
        ('scaler', StandardScaler())
    ]
)

ohe_transformer = Pipeline(
    steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('ohe', OneHotEncoder(handle_unknown='ignore'))
    ]
)


ordinal_transformer = Pipeline(
    steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('ordinal', OrdinalEncoder(categories=[parents_education_order,school_type_order]))
]
)


label_transformer = Pipeline(
    steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),
        ('label', OrdinalEncoder(categories=[internet_access_order]))
]
)

preprocessor = ColumnTransformer(
    transformers=[
        ('num', num_transformer, num_features),
        ('ohe', ohe_transformer, ohe_cat),
        ('ordinal', ordinal_transformer, ordinal_cat),
        ('label', label_transformer, label_cat)
    ]
)

model = LinearRegression()

pipe = Pipeline(
    steps=[
        ('preprocessor', preprocessor),
        ('model', model)
    ]
)

X = df.drop(columns=['final_grade'])
y = df['final_grade'].fillna(df['final_grade'].median())

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

pipe.fit(X_train, y_train)

y_pred = pipe.predict(X_test)

print(mean_absolute_error(y_test, y_pred))

import pickle
with open('model.pkl', 'wb') as f:
    pickle.dump(pipe, f)