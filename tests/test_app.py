import os
import pytest
from app import app
from ml.train_model import train_and_save_model

# Ensure model exists before testing
@pytest.fixture(scope="session", autouse=True)
def setup_model():
    if not os.path.exists('models/student_performance_model.pkl'):
        train_and_save_model()

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_app_starts(client):
    """Test 1: Application starts successfully."""
    assert client is not None

def test_homepage(client):
    """Test 2: Homepage returns HTTP 200."""
    response = client.get('/')
    assert response.status_code == 200
    assert b"Student Performance Prediction" in response.data

def test_health_endpoint(client):
    """Test 3: Health endpoint returns HTTP 200 and correct JSON."""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json == {"status": "healthy"}

def test_valid_prediction(client):
    """Test 4 & 6: Valid prediction request works and returns PASS or FAIL."""
    data = {
        'study_hours': 10,
        'attendance': 85,
        'internal_marks': 80,
        'assignment_score': 90,
        'previous_marks': 85
    }
    response = client.post('/predict', data=data)
    assert response.status_code == 200
    # The result box should have either 'pass' or 'fail' class
    assert b'Prediction: PASS' in response.data or b'Prediction: FAIL' in response.data

def test_invalid_input(client):
    """Test 5: Invalid/missing input is handled correctly."""
    # Missing input
    data = {
        'study_hours': 10,
        'attendance': 85
        # Missing other fields
    }
    response = client.post('/predict', data=data)
    assert response.status_code == 400
    assert b"error" in response.data

    # Out of range input
    data2 = {
        'study_hours': 25, # Invalid, max 24
        'attendance': 85,
        'internal_marks': 80,
        'assignment_score': 90,
        'previous_marks': 85
    }
    response2 = client.post('/predict', data=data2)
    assert response2.status_code == 400
    assert b"Study hours must be between 0 and 24." in response2.data
