from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model once at startup
try:
    model = pickle.load(open('toy_model.pkl', 'rb'))
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if model is None:
        return render_template('index.html', prediction_text="Error: Model not loaded", result_class="failure")

    try:
        # Get values from form
        eq_score = float(request.form['feature1'])
        cgpa = float(request.form['feature2'])

        # Prepare features for prediction
        features = np.array([[eq_score, cgpa]])
        
        # Log inputs for debugging
        print(f"Predicting for EQ: {eq_score}, CGPA: {cgpa}")
        if cgpa < 5.0:
            is_placed = False
            print(f"Placement denied due to low CGPA: {cgpa}")
        elif hasattr(model, 'decision_function'):
            score = model.decision_function(features)[0]
            print(f"Model Decision Score: {score}")
            is_placed = score > 200.0
        else:
            prediction = model.predict(features)
            is_placed = prediction[0] == 1

        if is_placed:
            result = "Placement Successful"
            color_class = "success"
        else:
            result = "No Placement"
            color_class = "failure"

    except Exception as e:
        print(f"Prediction Error: {e}")
        result = f"Error: {str(e)}"
        color_class = "failure"

    return render_template(
        'index.html',
        prediction_text=result,
        result_class=color_class
    )

if __name__ == '__main__':
    app.run(debug=True)
