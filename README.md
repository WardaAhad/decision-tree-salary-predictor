# Decision Tree Salary Predictor

A regression web application that estimates salary from employee position level using a scikit-learn Decision Tree Regressor, served through a FastAPI backend and Streamlit frontend.

## Screenshot

![Decision Tree Salary Predictor](screenshots/app_prediction.png)

## Overview

- **Dataset:** `Position_Salaries.csv` (`Position`, `Level`, `Salary`)
- **Model:** Decision Tree Regression trained in `notebook/Decision Tree.ipynb` and serialized to `backend/model.pkl`
- **API:** FastAPI (`POST /predict`) with interactive Swagger docs at `/docs`
- **Frontend:** Streamlit UI (`frontend/app.py`)

## Project Structure

```text
decision-tree-salary-predictor/
├── backend/
│   ├── main.py             # FastAPI server and /predict endpoint
│   ├── model.pkl           # Trained Decision Tree Regressor
│   └── requirements.txt
├── frontend/
│   └── app.py              # Streamlit UI
├── notebook/
│   └── Decision Tree.ipynb
├── Position_Salaries.csv
└── README.md
```

## Running Locally

### 1. Start the FastAPI backend

```bash
git clone https://github.com/WardaAhad/decision-tree-salary-predictor.git
cd decision-tree-salary-predictor
pip install -r backend/requirements.txt
uvicorn backend.main:app --reload
```

API docs are available at `http://127.0.0.1:8000/docs`.

### 2. Start the Streamlit frontend

```bash
streamlit run frontend/app.py
```

### Example API Request

`POST http://127.0.0.1:8000/predict`

```json
{
  "Level": 6.5
}
```

Response:

```json
{
  "Predicted Salary": 160000.0
}
```
