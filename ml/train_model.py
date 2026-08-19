import os
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

def generate_synthetic_data(num_samples=1000):
    """Generates synthetic dataset for student performance."""
    np.random.seed(42)
    
    # Features
    study_hours = np.random.uniform(0, 24, num_samples)
    attendance = np.random.uniform(30, 100, num_samples)
    internal_marks = np.random.uniform(0, 100, num_samples)
    assignment_score = np.random.uniform(0, 100, num_samples)
    previous_marks = np.random.uniform(0, 100, num_samples)
    
    # Rule for 'pass' target: combination of factors
    # We create a hidden score to decide pass/fail
    score = (study_hours * 2) + (attendance * 0.3) + (internal_marks * 0.2) + (assignment_score * 0.1) + (previous_marks * 0.2)
    
    # Threshold for passing
    threshold = np.percentile(score, 30) # Bottom 30% fail, top 70% pass
    
    target = (score >= threshold).astype(int)
    
    df = pd.DataFrame({
        'study_hours': study_hours,
        'attendance': attendance,
        'internal_marks': internal_marks,
        'assignment_score': assignment_score,
        'previous_marks': previous_marks,
        'pass': target
    })
    
    return df

def train_and_save_model():
    print("Training Student Performance Model...")
    
    # 1. Generate data
    df = generate_synthetic_data(1000)
    print("Dataset generated/loaded successfully.")
    
    # 2. Split dataset
    X = df[['study_hours', 'attendance', 'internal_marks', 'assignment_score', 'previous_marks']]
    y = df['pass']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 3. Train Logistic Regression
    model = LogisticRegression()
    model.fit(X_train, y_train)
    
    # 4. Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    
    # 5. Print accuracy
    print(f"Training completed.")
    print(f"Model Accuracy: {accuracy * 100:.2f}%")
    
    # 6. Save model
    os.makedirs('models', exist_ok=True)
    model_path = os.path.join('models', 'student_performance_model.pkl')
    joblib.dump(model, model_path)
    print(f"Model saved to {model_path}")

if __name__ == "__main__":
    train_and_save_model()
