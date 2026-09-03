import pickle
from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)

# Load model
with open("model.pkl", "rb") as f:
  model = pickle.load(f)

# HTML Web UI Template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>ML Prediction UI</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #f4f7f6; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; }
        .card { background: white; padding: 30px; border-radius: 10px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); width: 350px; text-align: center; }
        h2 { color: #333; margin-bottom: 20px; }
        label { display: block; text-align: left; margin: 10px 0 5px; font-weight: bold; color: #555; }
        input[type="number"] { width: 100%; padding: 10px; border: 1px solid #ccc; border-radius: 5px; box-sizing: border-box; }
        button { width: 100%; background: #28a745; color: white; border: none; padding: 12px; margin-top: 20px; font-size: 16px; border-radius: 5px; cursor: pointer; }
        button:hover { background: #218838; }
        .result { margin-top: 20px; padding: 15px; background: #e8f5e9; border: 1px solid #c8e6c9; border-radius: 5px; color: #2e7d32; font-size: 18px; font-weight: bold; }
    </style>
</head>
<body>
    <div class="card">
        <h2>ML Prediction Web UI</h2>
        <form action="/predict" method="POST">
            <label for="age">Age:</label>
            <input type="number" id="age" name="age" value="{{ age if age else 30 }}" required>
            
            <label for="income">Income ($):</label>
            <input type="number" id="income" name="income" value="{{ income if income else 50000 }}" required>
            
            <button type="submit">Predict</button>
        </form>

        {% if prediction is not none %}
        <div class="result">
            Prediction Result: {{ prediction }}
        </div>
        {% endif %}
    </div>
</body>
</html>
"""


@app.route("/", methods=["GET"])
def home():
  # Render HTML UI
  return render_template_string(HTML_TEMPLATE, prediction=None)


@app.route("/predict", methods=["POST"])
def predict():
  # Handles both JSON (from curl) and Web Form (from Browser)
  if request.is_json:
    data = request.get_json()
    age = data.get("age", 0)
    income = data.get("income", 0)
    prediction = model.predict([[age, income]])
    return jsonify({"prediction": int(prediction[0])})

  # Handle HTML Form submission
  age = int(request.form.get("age", 0))
  income = int(request.form.get("income", 0))
  prediction = model.predict([[age, income]])

  return render_template_string(
      HTML_TEMPLATE,
      prediction=int(prediction[0]),
      age=age,
      income=income,
  )


if __name__ == "__main__":
  app.run(host="0.0.0.0", port=8000)
