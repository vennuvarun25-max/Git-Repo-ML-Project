from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import pickle
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import os

app = Flask(__name__)
CORS(app)

BASE = os.path.dirname(__file__)

# ---------------- TRAIN ML MODEL ----------------
data = pd.DataFrame({
    'CGPA': [8.5,7.2,9.1,6.8,7.9,8.8,6.5,9.0,7.5,8.0,7.1,8.3,8.6,6.7,7.8,9.3,8.9,7.4,6.9,8.1],
    'Internships': [2,1,3,0,1,2,0,3,1,2,1,2,2,0,1,3,2,1,0,2],
    'Aptitude': [78,65,88,55,70,84,50,90,68,75,62,81,86,54,72,93,85,67,58,76],
    'Communication': [8,6,9,5,7,8,4,9,6,7,6,8,8,5,7,9,8,6,5,7],
    'Placed': [1,0,1,0,1,1,0,1,0,1,0,1,1,0,1,1,1,0,0,1]
})

X = data.drop("Placed", axis=1)
y = data["Placed"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = LogisticRegression()
model.fit(X_scaled, y)

pickle.dump(model, open(os.path.join(BASE, "model.pkl"), "wb"))
pickle.dump(scaler, open(os.path.join(BASE, "scaler.pkl"), "wb"))

# ---------------- LOAD ----------------
model = pickle.load(open(os.path.join(BASE, "model.pkl"), "rb"))
scaler = pickle.load(open(os.path.join(BASE, "scaler.pkl"), "rb"))

# ---------------- API ----------------
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    vals = np.array([[ 
        float(data["cgpa"]),
        int(data["internships"]),
        float(data["aptitude"]),
        float(data["communication"])
    ]])

    scaled = scaler.transform(vals)
    probability = model.predict_proba(scaled)[0][1] * 100

    return jsonify({"probability": round(probability, 2)})

if __name__ == "__main__":
    app.run(debug=True)