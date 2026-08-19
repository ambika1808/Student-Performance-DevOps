import os
from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd

app = Flask(__name__)

MODEL_PATH = os.path.join('models', 'student_performance_model.pkl')
model = None

def load_model():
    global model
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
    else:
        print(f"Warning: Model file not found at {MODEL_PATH}.")

load_model()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return jsonify({"error": "Model not loaded. Please train the model first."}), 500

    try:
        # Extract features from form
        study_hours = float(request.form.get('study_hours'))
        attendance = float(request.form.get('attendance'))
        internal_marks = float(request.form.get('internal_marks'))
        assignment_score = float(request.form.get('assignment_score'))
        previous_marks = float(request.form.get('previous_marks'))

        # Simple validation
        if not (0 <= study_hours <= 24):
            return jsonify({"error": "Study hours must be between 0 and 24."}), 400
        if not (0 <= attendance <= 100):
            return jsonify({"error": "Attendance must be between 0 and 100."}), 400
        if not (0 <= internal_marks <= 100):
            return jsonify({"error": "Internal marks must be between 0 and 100."}), 400
        if not (0 <= assignment_score <= 100):
            return jsonify({"error": "Assignment score must be between 0 and 100."}), 400
        if not (0 <= previous_marks <= 100):
            return jsonify({"error": "Previous marks must be between 0 and 100."}), 400

        # Predict
        features = pd.DataFrame([[study_hours, attendance, internal_marks, assignment_score, previous_marks]],
                                columns=['study_hours', 'attendance', 'internal_marks', 'assignment_score', 'previous_marks'])
        
        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)[0][prediction]

        result = "PASS" if prediction == 1 else "FAIL"
        
        if result == "PASS":
            explanation = "The student has a high probability of passing."
        else:
            explanation = "The student may require additional academic support."

        return render_template('index.html', 
                               prediction=result, 
                               probability=round(probability * 100, 2),
                               explanation=explanation)

    except (ValueError, TypeError):
        return jsonify({"error": "Invalid or missing input. Please enter valid numeric values for all fields."}), 400
    except Exception as e:
        return jsonify({"error": f"An error occurred: {str(e)}"}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
