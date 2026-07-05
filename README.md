# Student Placement Predictor 🎓

An end-to-end Machine Learning web application designed to evaluate a student's campus placement probability based on core academic performance indicators, soft skills, technical proficiency, and program dedication. 

The system trains a **Random Forest Classifier** on student attributes and serves real-time binary classifications through a containerized **Flask** micro-service with a beautiful, premium, responsive front-end UI.

## Features & Academic Indicators

The model uses the following features to evaluate placement status:
1. **Cumulative GPA (Max 10.0)** - Core academic rating indicator.
2. **Communication Skills (0 - 10)** - Evaluation of soft skills and presentation.
3. **Resume Rating (0 - 10)** - Metric indicating CV strength, project experience, and formatting.
4. **Coding Score (0 - 10)** - Evaluation of technical/coding capabilities.
5. **Placement Attendance (%)** - Attendance at placement training sessions and pre-placement talks (reflects dedication).

---

## Project Structure

```text
├── static/
│   ├── css/
│   │   └── style.css          # Modern, responsive design system stylesheet
│   └── js/
│       └── script.js          # Asynchronous form submission and UI state handler
├── templates/
│   └── index.html             # UI layout and form structures
├── app.py                     # Flask server with REST API endpoint
├── generate_dataset.py        # Python script to generate synthetic student dataset
├── train.py                   # Model training and serialization script
├── test_app.py                # Automated Flask API and router unit tests
├── requirements.txt           # Python library dependencies
├── Dockerfile                 # Docker configuration for containerization
├── docker-compose.yml         # Docker-compose configuration mapping services
└── README.md                  # Project documentation
```

---

## Local Setup and Running

Follow these steps to set up and run the application locally without Docker.

### Prerequisites
* Python 3.10+ installed.

### 1. Create Virtual Environment
Create and activate a virtual environment:
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate Data and Train the Model
Run the data generator followed by the training script:
```bash
python generate_dataset.py
python train.py
```
This generates a synthetic dataset `placement_data.csv` and trains a `RandomForestClassifier`, saving it as `model.pkl`.

### 4. Run the Flask Web Application
```bash
python app.py
```
The server will start at [http://127.0.0.1:5000/](http://127.0.0.1:5000/). Open this address in your browser to interact with the application.

---

## Running with Docker (Containerized)

You can build and run the entire application using Docker, which installs dependencies, generates the dataset, trains the model, and launches the server.

### Option 1: Docker Compose (Recommended)
Launch the container with a single command:
```bash
docker-compose up --build
```

### Option 2: Docker CLI
If you prefer building and running manually via Docker CLI:
```bash
# Build the image
docker build -t student-placement-predictor .

# Run the container
docker run -p 5000:5000 student-placement-predictor
```

Once running, navigate to [http://localhost:5000](http://localhost:5000) in your web browser.

---

## Testing

Run the automated test suite to verify the application:
```bash
# Activate your local virtual environment first
python -m unittest test_app.py
```
The test suite validates:
* The availability of the index page template.
* Form post requests with valid inputs (expects `success: True`).
* Out-of-bounds input error handling (expects `400 Bad Request` and `success: False`).
* Missing request parameter handling.

---

## Deployment to Render

This application is ready to be deployed to [Render](https://render.com) using the blueprint definition in `render.yaml`.

### Steps:
1. Push this repository to your GitHub account.
2. Sign in to your **Render Dashboard**.
3. Click on **Blueprints** on the top menu, then click **New Blueprint Instance**.
4. Connect your GitHub repository.
5. Render will automatically detect the `render.yaml` configuration and set up a containerized Web Service using the `Dockerfile`.
6. Click **Approve** to build and launch the service.

