# DevOps Concepts Demonstrated

This project showcases several fundamental DevOps concepts:

### 1. Version Control & Git Branching
All code is maintained using **Git**. This enables versioning, easy collaboration, and tracking of historical changes. Git branching allows developers to work on new features (`feature/xyz`) without breaking the main codebase.

### 2. Continuous Integration (CI)
Using **GitHub Actions**, a CI pipeline is automatically triggered on every push or pull request. The pipeline ensures that:
- Dependencies are installed correctly.
- The machine learning model trains without errors.
- Automated tests pass.
- The Docker image builds successfully.

This prevents broken code from being merged into the main branch.

### 3. Automated Testing
Tests written with **PyTest** automatically verify that the application behaves as expected. The CI pipeline runs these tests, ensuring regressions are caught early.

### 4. Docker Containerization
The application is packaged into a **Docker Container**, bundling the application, ML model, and all dependencies into a single isolated unit. This eliminates the "it works on my machine" problem and ensures consistent behavior across development, testing, and production environments.

### 5. Infrastructure Consistency
The `Dockerfile` defines the exact system requirements, Python version (`3.11-slim`), and server (`gunicorn`). This ensures the deployment infrastructure is consistent and reproducible.

### 6. Health Checks
The `/health` API endpoint allows deployment platforms (like Docker Swarm, Kubernetes, or AWS ECS) to automatically verify that the container is running and healthy. If it fails, the container can be restarted automatically.

### 7. Reproducible Builds
Dependencies are pinned in `requirements.txt`. The ML model training script (`ml/train_model.py`) contains a fixed random seed (`np.random.seed(42)`). This ensures that builds are consistent and reproducible every time.

## CI/CD Pipeline Diagram

```text
Developer Push Code
        │
        ▼
   GitHub Repository
        │
        ▼
  GitHub Actions (CI)
  ├── 1. Checkout Code
  ├── 2. Setup Python Environment
  ├── 3. Install Dependencies
  ├── 4. Train/Verify ML Model
  ├── 5. Run PyTest (Automated Tests)
  └── 6. Build Docker Image
        │
        ▼
   (Future CD Step)
  Push Image to Registry / Deploy to Cloud
```
