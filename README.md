# Student Performance Prediction with Automated CI/CD

## Project Overview
This project is a simple, beginner-friendly web application that predicts a student's performance (PASS or FAIL) based on their academic metrics. It is built as a final-year B.Tech project to demonstrate practical **DevOps and CI/CD concepts**. 

The main focus of this project is not complex Machine Learning, but rather the **DevOps pipeline** that tests, packages, and prepares the application for deployment.

## Features
- **Machine Learning**: A Logistic Regression model predicts student outcomes.
- **Web Interface**: A clean, responsive form to input student data.
- **Automated Testing**: PyTest verifies application health and logic.
- **Dockerized**: Fully containerized with a production-ready Gunicorn server.
- **CI/CD Pipeline**: GitHub Actions automatically tests the code and builds the Docker image on every push.

## Technology Stack
- **Python**: Core programming language.
- **Flask**: Lightweight backend web framework.
- **Scikit-learn**: Machine learning library used for Logistic Regression.
- **PyTest**: Automated testing framework.
- **Git & GitHub**: Version control and code hosting.
- **GitHub Actions**: Continuous Integration (CI) platform.
- **Docker**: Containerization technology to package the application.
- **HTML/CSS/JS**: Vanilla frontend technologies.

## Architecture

```text
  [User Browser]
        │
    (HTTP GET/POST)
        │
  [Docker Container]
   ├── [Gunicorn WSGI]
   │    └── [Flask App]
   │         ├── [ML Model (Joblib)]
   │         └── [HTML Templates]
```

## Project Structure
- `app.py`: The main Flask web server.
- `ml/train_model.py`: Script to generate synthetic data and train the ML model.
- `models/`: Directory containing the trained `.pkl` model.
- `tests/test_app.py`: Automated test cases.
- `Dockerfile`: Instructions for building the Docker image.
- `.github/workflows/ci.yml`: The GitHub Actions CI pipeline configuration.
- `docs/DEVOPS.md`: Detailed explanation of DevOps concepts.

---

## Local Setup

Follow these exact steps to run the application on your machine:

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd student-performance-devops
   ```

2. **Create and activate a virtual environment:**
   - On Windows:
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   - On Mac/Linux:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Train the Machine Learning model:**
   ```bash
   python ml/train_model.py
   ```

5. **Run automated tests:**
   ```bash
   pytest
   ```

6. **Start the application:**
   ```bash
   python app.py
   ```
   Open `http://127.0.0.1:5000` in your web browser.

---

## Docker Setup

To run the application using Docker:

1. **Build the Docker image:**
   ```bash
   docker build -t student-performance-app .
   ```

2. **Run the Docker container:**
   ```bash
   docker run -p 5000:5000 student-performance-app
   ```
   The application is now accessible at `http://localhost:5000`.

---

## CI/CD (Continuous Integration)

This project uses **GitHub Actions**. Whenever code is pushed to the `main` branch, or a pull request is created, the CI pipeline (`.github/workflows/ci.yml`) automatically executes the following steps:
1. Checks out the code.
2. Sets up Python 3.11.
3. Installs dependencies from `requirements.txt`.
4. Runs the model training script to ensure it works.
5. Runs `pytest` to verify all tests pass.
6. Builds the Docker image.

If any of these steps fail, GitHub will flag the commit with a red cross, preventing broken code from being deployed.

---

## Testing Explained

Why do we automate testing? We automate tests to ensure that new code changes do not break existing functionality. 
Run the tests using:
```bash
pytest
```
The tests check:
- If the application starts successfully.
- If the homepage loads correctly (HTTP 200).
- If the `/health` endpoint responds with a healthy status.
- If predictions work correctly with valid data.
- If invalid data (like out-of-range numbers) is handled properly.

---

## DevOps Viva Questions & Explanations

- **Why is Git used?** To track changes in source code over time, allowing multiple developers to collaborate without overwriting each other's work.
- **Why is GitHub used?** To host the Git repository remotely, providing a platform for collaboration, code reviews (Pull Requests), and CI/CD pipelines.
- **What is CI/CD?** Continuous Integration (CI) automates code testing and building. Continuous Delivery/Deployment (CD) automates releasing the code to production.
- **Why do we use containers (Docker)?** Containers package an application with all its dependencies. This ensures it runs exactly the same way on a developer's laptop, in the testing environment, and in production ("it works on my machine" is solved).
- **Why is Flask used?** It is a lightweight web framework that is easy to understand and perfect for simple APIs and web interfaces.
- **Why is Logistic Regression used?** It is a simple, highly interpretable machine learning algorithm well-suited for binary classification problems like predicting PASS or FAIL.

## Future Enhancements
- Cloud deployment (AWS EC2, Render, or Heroku)
- Database integration to track user predictions over time
- Automated model retraining with new data
- Prometheus/Grafana monitoring for container health
