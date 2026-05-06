import pickle
import pandas as pd

with open('model/model.pkl', 'rb') as f:
    model = pickle.load(f)


def predict_out(user_input : dict):
    df = pd.DataFrame(user_input)

    prediction = int(model.predict(user_input)[0])

    return prediction