from flask import Flask, render_template, request
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import load_model
import numpy as np
import joblib

# Load model and scaler
model = load_model('models/best_model.keras')
scaler = joblib.load('models/scaler_data.sav')

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('Index.html')

@app.route('/return_result', methods=['POST'])
def return_result():
    try:
        # Extract and clean input
        time = int(request.form['time'].strip())
        fear = int(request.form['fear'].strip())
        event = int(request.form['event'].strip())
        outside = int(request.form['outside'].strip())
        drain = int(request.form['drain'].strip())
        friends = int(request.form['friends'].strip())
        pfrequency = int(request.form['pfrequency'].strip())

        # Prepare input
        test_data = np.array([time, fear, event, outside, drain, friends, pfrequency]).reshape(1, -1)
        test_data_scaled = scaler.transform(test_data)

        # Predict
        prediction = model.predict(test_data_scaled)
        label = int(np.argmax(prediction, axis=1)[0])

        # Map to label
        if label == 0:
            message = "Extrovert"
        elif label == 1:
            message = "Introvert"
        else:
            message = "Unknown"

        print(f"Input: {test_data}, Prediction: {label} ({message})")

        return render_template('Index.html', result=message)

    except Exception as e:
        print("Error:", e)
        return render_template('Index.html', result="Error in input")

app.run(debug=True)
