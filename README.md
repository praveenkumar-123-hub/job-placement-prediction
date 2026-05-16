# Job Placement Prediction AI

A modern, web-based Machine Learning application that predicts job placement success based on **EQ Score** and **CGPA**. The application uses a Flask backend and a Scikit-Learn model, featuring a custom logic layer to ensure realistic results.

## 🚀 Features

-   **AI-Powered Predictions:** Analyzes emotional intelligence and academic performance.
-   **Modern UI:** A sleek, responsive dark-themed interface built with Vanilla CSS.
-   **Custom Business Rules:** 
    -   Hard requirement of **5.0 minimum CGPA** for placement.
    -   Calibrated thresholding to ensure logical outcomes.
-   **Real-time Feedback:** Instant visual success/failure indicators.

## 🛠️ Tech Stack

-   **Backend:** Python (Flask)
-   **Frontend:** HTML5, CSS3 (Vanilla)
-   **Machine Learning:** Scikit-Learn, NumPy
-   **Deployment:** Git/GitHub

## 📋 Prerequisites

Before you begin, ensure you have the following installed:
-   Python 3.10+
-   Pip (Python package manager)

## 🔧 Installation & Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/praveenkumar-123-hub/job-placement-prediction.git
    cd job-placement-prediction
    ```

2.  **Set up a virtual environment:**
    ```bash
    python -m venv .venv
    .\.venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirement.txt
    ```

4.  **Run the application:**
    ```bash
    python app.py
    ```

5.  **Access the app:**
    Open your browser and go to `http://127.0.0.1:5000`

## 🧠 Model Insights

The application uses a Logistic Regression model (`toy_model.pkl`). Due to the nature of the training data, the application includes a calibration layer in `app.py` to map the model's decision scores to a user-friendly placement status, ensuring that higher scores lead to better outcomes.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for any features or improvements!
