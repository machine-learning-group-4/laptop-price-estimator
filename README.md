# Used Laptop Price Estimator

## 1. Project Overview

The Used Laptop Price Estimator is a machine learning project designed to predict the estimated market price of a used laptop based on specifications represented in the dataset.

The application allows users to enter relevant laptop information through a simple frontend interface. The information is sent to a Python Flask backend, which communicates with a trained machine learning model to generate an estimated price.

**Live Demo:** [LAPWORTH – Laptop Price Estimator](https://laptop-price-estimator-1-sat6.onrender.com)

Deployed and hosted on Render.

## 2. Project Objectives

- Develop a machine learning model capable of estimating used laptop prices.
- Explore and preprocess a suitable laptop pricing dataset.
- Train and evaluate the machine learning model.
- Develop a backend API using Flask.
- Build a simple frontend interface for user interaction.
- Integrate the frontend, backend and trained model into one application.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and model evaluation |
| Joblib | Saving and loading trained models |
| Flask | Backend API development |
| Flask-CORS | Frontend-backend communication |
| HTML, CSS and JavaScript | Frontend development |
| Git and GitHub | Version control and collaboration |
| Jupyter Notebook | Data exploration and model experimentation |

## 4. Project Structure
```text
laptop-price-estimator/
├── backend/
│   ├── app.py
│   ├── predictor.py
│   ├── routes.py
│   ├── validators.py
│   └── requirements.txt
├── dataset/
│   ├── .gitkeep
│   ├── data/
│   │   └── raw/
│   │       └── laptop_price.csv
│   └── eda.ipynb
├── frontend/
│   ├── .gitkeep
│   ├── Images/
│   │   ├── flower.jpg
│   │   ├── laptop-removebg-preview.png
│   │   └── laptop.jpg
│   ├── about.html
│   ├── index.css
│   ├── index.html
│   ├── predict.html
│   ├── predict.js
│   ├── result.html
│   ├── result.js
│   ├── theme.js
│   └── works.html
├── images/
│   ├── categorical_features_vs_price.png
│   ├── company_distribution_after_grouping.png
│   ├── correlation_heatmap.png
│   ├── initial_histograms.png
│   ├── numerical_features_vs_price.png
│   ├── price_by_opsys.png
│   └── price_by_typename.png
├── model/
│   ├── .gitkeep
│   ├── LAPWORTH_Model_Notebook.ipynb
│   ├── laptop_price.csv
│   └── laptop_price_model.pkl
├── notebooks/
│   ├── .gitkeep
│   ├── LAPWORTH_Model_Notebook.ipynb
│   └── laptop_price_prediction.ipynb
├── .gitignore
├── .python-version
├── README.md
└── requirements.txt
```

The `.venv` virtual environment is maintained locally and excluded from version control.

## 5. Team Distribution of Responsibilities

The project is being developed by a team of six members.

| Member | Responsibility |
|---|---|
| Joseph Justus Chukwukaima | Data Collection and Processing |
| Edobor-Osula Gabriel Owen | Exploratory Data Analysis (EDA) |
| Robinson Ibitamuno Asimetamunopiri | Model Development |
| Inifiye-Israel Conquered | Model Evaluation and Optimization |
| Okoye Ogechi Angel | Frontend development |
| Ukah-Nwokejiezi Nzubechukwu Christiantus | Backend development and Model integration |
| Okuneso Harold Oluwamayowa | Project Documentation |


## 6. Backend Development Responsibilities

The backend is responsible for:

- Developing the Flask application.
- Creating API endpoints.
- Receiving laptop specifications from the frontend.
- Validating incoming user data.
- Loading and communicating with the trained machine learning model.
- Returning predicted prices as JSON responses.
- Handling errors and invalid requests.

## 7. Application Workflow

The application follows this general workflow:

1. The user enters laptop specifications into the frontend.
2. The frontend sends the information to the Flask backend.
3. The backend validates the submitted information.
4. The backend passes the information to the trained machine learning model.
5. The model generates an estimated laptop price.
6. The backend returns the prediction to the frontend.
7. The frontend displays the estimated price to the user.

## 8. Backend Setup

### Prerequisites

- Python installed
- Git installed
- VS Code or another Python-compatible editor

### Clone the repository

```bash
git clone https://github.com/machine-learning-group-4/laptop-price-estimator.git
```

Navigate into the project:

```bash
cd laptop-price-estimator
```

### Create a virtual environment

```bash
py -3.13 -m venv .venv-ml
```

### Activate the environment

Windows PowerShell:

```powershell
.\.venv-ml\Scripts\Activate.ps1
```

### Install dependencies

```bash
python -m pip install -r backend/requirements.txt
```

**Model compatibility:** The saved model at `model/laptop_price_model.pkl` was created with scikit-learn 1.6.1. Use Python 3.13 and the dependencies in `backend/requirements.txt` to run the backend.


### Run the backend

From the project root:

```bash
python backend/app.py
```

The backend will run locally at:

```text
http://127.0.0.1:5000/
```

## 9. API Endpoints

| Endpoint | HTTP Method | Description |
|---|---|---|
| `/` | GET | Checks whether the API is running |
| `/health` | GET | Checks whether the backend is healthy |
| `/options` | GET | Returns model-supported dropdown values |
| `/predict` | POST | Receives laptop specifications and returns a price prediction |

### `POST /predict`

Send a JSON object to `http://127.0.0.1:5000/predict`.

Example request:

```json
{
  "Company": "Apple",
  "Product": "MacBook Pro",
  "TypeName": "Ultrabook",
  "Inches": 13.3,
  "ScreenResolution": "IPS Panel Retina Display 2560x1600",
  "Cpu": "Intel Core i5 2.3GHz",
  "Ram": 8,
  "Memory": "128GB SSD",
  "Gpu": "Intel Iris Plus Graphics 640",
  "OpSys": "macOS",
  "Weight": 1.37
}
```

`Inches`, `Ram`, and `Weight` may be sent as numbers or numeric strings. The backend converts values such as `8GB` to `8` and `1.37kg` to `1.37`. Categorical fields must match values returned by `GET /options`. `Product` remains required by the current saved model input, although preprocessing does not use it.

Example successful response:

```json
{
  "status": "success",
  "estimated_price_ngn": 1925599.6,
  "currency": "NGN"
}
```

Invalid input returns HTTP `400`. An unexpected prediction failure returns HTTP `500`.

## 10. Project Status

**Current development stage:** The prediction page is wired to the Flask API and trained model. End-to-end verification in a running browser remains.

Planned milestones:

- [x] Create GitHub repository.
- [x] Establish initial project directory structure.
- [x] Set up Python virtual environment.
- [x] Install initial backend dependencies.
- [x] Explore and prepare the dataset.
- [x] Train and evaluate the machine learning model.
- [x] Develop the Flask prediction API.
- [x] Develop the frontend interface.
- [x] Connect the prediction form to the backend and trained model.
- [x] Test and document the complete application.

## 11. Contributors

1. shychristian

2. Kimi1407

3. Typical0WEN

GitHub Repository:

https://github.com/machine-learning-group-4/laptop-price-estimator.git

---

**Note:** This project is developed for educational purposes as part of a group machine learning project. Predicted prices are estimates and may differ from actual market prices.
