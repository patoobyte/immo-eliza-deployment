# 🏘️ ImmoEliza - Belgian Real Estate Price Prediction Deployment 🏡

[![Made with Python](https://forthebadge.com/api/badges/generate?panels=2&primaryLabel=Made+with&secondaryLabel=Python&primaryBGColor=%2383ba7c&primaryTextColor=%23FFFFFF&secondaryBGColor=%23426f3c&secondaryTextColor=%23FFFFFF&primaryFontSize=12&primaryFontWeight=600&primaryLetterSpacing=2&primaryFontFamily=Roboto&primaryTextTransform=uppercase&secondaryFontSize=12&secondaryFontWeight=900&secondaryLetterSpacing=2&secondaryFontFamily=Montserrat&secondaryTextTransform=uppercase&secondaryIcon=python&secondaryIconColor=%23FFFFFF&secondaryIconSize=17&secondaryIconPosition=right)](https://forthebadge.com)

## 🚀 Project Context

ImmoEliza is a Belgian real estate price prediction project developed during the AI & Data Science Bootcamp at [BeCode](https://becode.org/).

This repository contains the deployment layer of the project. It connects a web form to a trained XGBoost model so users can enter property information and receive an estimated sale price.

The model training, cleaning, and evaluation work was completed separately. This repository focuses on making the trained model usable through a web application.

---

## ✅ What The App Does

The application lets a user submit property details through a web form and returns an estimated sale price for Belgian real estate.

Main flow:

- the user fills in property information in the Flask frontend
- the frontend validates the form and sends the input to the FastAPI prediction API
- the API prepares the input data for the trained model
- the XGBoost pipeline returns a predicted price
- the result page displays the estimate and a short summary of the submitted property

The prediction should be understood as an estimate, not as an official valuation.

---

## 🔍 Application Structure

The project is split into two main parts:

### ✨ Frontend

Folder: `frontend/`

The frontend is a Flask application responsible for:

- rendering the home page
- rendering the prediction form
- validating required fields before sending the request
- preserving submitted form data when an error occurs
- displaying the result page
- serving static CSS and image assets

### 📊 Prediction API

Folder: `api/`

The API is a FastAPI application responsible for:

- receiving prediction requests
- applying default values for missing model inputs
- running feature engineering
- loading the trained XGBoost pipeline
- returning the predicted price as JSON

---

## 💻 Model

The deployed model is an XGBoost regression pipeline trained to estimate Belgian real estate sale prices.

The final pipeline is stored in:

```text
api/xgboost_pipeline.joblib
```

This repository does not retrain the model. It loads the saved pipeline and uses it for inference.

---

## 📂 Project Structure

```text
.
api/                         # FastAPI prediction backend
|-- data/                    # External/reference data used during prediction
|-- app.py                   # API routes and request validation
|-- config.py                # Model paths, default inputs, and feature lists
|-- features_engineer.py     # Feature engineering used before prediction
|-- predict.py               # Loads model and returns predictions
|-- xgboost_pipeline.joblib  # Trained XGBoost model
frontend/                    # Flask web application
|-- static/                  # CSS, images, and other static assets
|-- templates/               # HTML pages rendered by Flask
|-- flask_app.py             # Frontend routes, form handling, and API calls
|-- front_config.py          # Frontend configuration, including API URL
requirements.txt             # Python dependencies
README.md                    # Project documentation
```

---

## 🛠️ Local Development

This project is intended to be deployed as a web application. The steps below are mainly for local development, review, and testing before deployment.

Run all commands from the project root.

### 1. Create a virtual environment

```bash
python -m venv .venv
```

Activate it.

On Windows:

```bash
.venv\Scripts\activate
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the prediction API

The FastAPI backend runs on port `8000` by default:

```bash
uvicorn api.app:app --host 127.0.0.1 --port 8000 --reload
```

### 4. Start the Flask frontend

In a second terminal, with the virtual environment activated:

```bash
python -m flask --app frontend.flask_app run --debug
```

Note: The `--debug` flag enables Flask's debug mode, which automatically reloads the application when code changes are detected and displays detailed error information during development.

The frontend runs on:

```text
http://localhost:5000
```

The Flask frontend expects the prediction API URL to be configured in:

```text
frontend/front_config.py
```

---

## ❗Limitations & Disclaimer

The application provides a model-based estimate, not an official appraisal.

The result should be interpreted as decision-support information, not as financial, legal, or real estate advice.

---

## ⌚ Timeline

The project was completed over 5 days.

---

## 🐈‍⬛ Personal Situation 🐾

This project was completed as part of the AI & Data Science Bootcamp at [BeCode](https://becode.org/) in 2026.
