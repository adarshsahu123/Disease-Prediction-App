from flask import Flask ,request,jsonify
import joblib
import pandas as pd

# run app
app = Flask(__name__)

# load the trained model
model = joblib.load("random_forest_disease.pkl")

@app.route("/predict",methods = ["POST"])

def predict():
    data = request.json

    input_df = pd.DataFrame([
        {
            "gender": data["gender"],
            "age": data["age"],
            "hypertension": data["hypertension"],
            "heart_disease": data["heart_disease"],
            "smoking_history": data["smoking_history"],
            "bmi": data["bmi"],
            "HbA1c_level": data["HbA1c_level"],
            "blood_glucose_level" : data["blood_glucose_level"]
        }
    ])

    prediction = model.predict(input_df)[0]

    return jsonify({"prediction": int(prediction)})

if __name__ == "__main__":
    app.run(debug= True)