from flask import Flask, request, jsonify, render_template
import pandas as pd
import numpy as np
import joblib
import os

app = Flask(__name__)

# Global model variable
model = None
model_path = 'model.pkl'

def load_model():
    global model
    if os.path.exists(model_path):
        try:
            model = joblib.load(model_path)
            print("Model loaded successfully.")
        except Exception as e:
            print(f"Error loading model: {e}")
    else:
        print(f"Model file not found at {model_path}. Please run train.py first.")

# Load model at startup
load_model()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    global model
    if model is None:
        # Try loading again in case it was created after startup
        load_model()
        if model is None:
            return jsonify({
                'success': False,
                'error': 'Model is not trained yet. Please run train.py to train the model.'
            }), 503

    try:
        # Get data from request
        data = request.get_json(silent=True)
        if not data:
            return jsonify({'success': False, 'error': 'No input data provided. Format must be JSON.'}), 400

        # Extract features
        try:
            cgpa = float(data.get('cgpa'))
            communication_skills = float(data.get('communication_skills'))
            resume_rating = float(data.get('resume_rating'))
            coding_score = float(data.get('coding_score'))
            placement_attendance = float(data.get('placement_attendance'))
        except (TypeError, ValueError):
            return jsonify({'success': False, 'error': 'All features must be numeric.'}), 400

        # Validate inputs
        if not (0.0 <= cgpa <= 10.0):
            return jsonify({'success': False, 'error': 'Cumulative GPA must be between 0.0 and 10.0.'}), 400
        if not (0.0 <= communication_skills <= 10.0):
            return jsonify({'success': False, 'error': 'Communication Skills must be between 0.0 and 10.0.'}), 400
        if not (0.0 <= resume_rating <= 10.0):
            return jsonify({'success': False, 'error': 'Resume Rating must be between 0.0 and 10.0.'}), 400
        if not (0.0 <= coding_score <= 10.0):
            return jsonify({'success': False, 'error': 'Coding Score must be between 0.0 and 10.0.'}), 400
        if not (0.0 <= placement_attendance <= 100.0):
            return jsonify({'success': False, 'error': 'Placement Attendance must be between 0.0% and 100.0%.'}), 400

        # Create input DataFrame with correct column names matching training data
        input_data = pd.DataFrame([{
            'CGPA': cgpa,
            'CommunicationSkills': communication_skills,
            'ResumeRating': resume_rating,
            'CodingScore': coding_score,
            'PlacementAttendance': placement_attendance
        }])

        # Perform inference
        prediction = model.predict(input_data)[0]
        probabilities = model.predict_proba(input_data)[0]
        placed_prob = probabilities[1]

        return jsonify({
            'success': True,
            'placed': int(prediction),
            'probability': float(placed_prob)
        })

    except Exception as e:
        return jsonify({'success': False, 'error': f'An internal server error occurred: {str(e)}'}), 500

if __name__ == '__main__':
    # Bind to all interfaces for container availability
    app.run(host='0.0.0.0', port=5000, debug=True)
