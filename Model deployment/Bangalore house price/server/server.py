from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import json
import numpy as np

app = Flask(__name__)
CORS(app)  # Enable CORS

# Load artifacts once
with open("./artifacts/columns.json", "r") as f:
    data_columns = json.load(f)['data_columns']

model = pickle.load(open("./artifacts/Banglore_prices_model.pickle", "rb"))

def predict_price(location, sqft, bhk, bath):
    try:
        loc_index = data_columns.index(location.lower())
    except:
        loc_index = -1

    x = np.zeros(len(data_columns))
    x[0] = sqft
    x[1] = bath
    x[2] = bhk
    if loc_index >= 0:
        x[loc_index] = 1

    price = model.predict([x])[0]
    return round(price, 2)

@app.route('/api/get_location_names', methods=['GET'])
def get_location_names():
    # Return locations from 3rd index onwards
    locations = [loc.title() for loc in data_columns[3:]]
    return jsonify({'locations': locations})

@app.route('/api/predict_home_price', methods=['POST'])
def predict_home_price():
    data = request.get_json()
    sqft = float(data['total_sqft'])
    bhk = int(data['bhk'])
    bath = int(data['bath'])
    location = data['location'].lower()

    estimated_price = predict_price(location, sqft, bhk, bath)
    return jsonify({'estimated_price': estimated_price})

if __name__ == "__main__":
    app.run(debug=True)
