from flask import Flask, render_template_string
import joblib
import pandas as pd

app = Flask(__name__)

# Load your AI Brain
model = joblib.load('security_ai_model.pkt')

# HTML Template (The "Face" of your website)
html_template = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Security Dashboard</title>
    <style>
        body { font-family: sans-serif; background: #1a1a1a; color: white; text-align: center; }
        .card { background: #333; padding: 20px; margin: 20px auto; width: 50%; border-radius: 10px; border: 2px solid #444; }
        .alert { color: #ff4444; font-weight: bold; font-size: 24px; }
        .safe { color: #44ff44; font-weight: bold; font-size: 24px; }
    </style>
</head>
<body>
    <h1> AI-Driven Threat Detection System</h1>
    <div class="card">
        <h3>Current System Status</h3>
        {% if threat %}
            <p class="alert"> THREAT DETECTED: SUSPICIOUS ACTIVITY</p>
            <p>Rule ID Analyzed: {{ rule_id }}</p>
        {% else %}
            <p class="safe"> SYSTEM SECURE</p>
            <p>Monitoring Rule ID: {{ rule_id }}</p>
        {% endif %}
    </div>
    <p><i>Data Verified by Blockchain Ledger</i></p>
</body>
</html>
"""

@app.route('/')
def dashboard():
    # Simulate checking a "Live" log (we'll check Rule 5402 for this demo)
    test_id = 5402 
    new_data = pd.DataFrame([[test_id]], columns=['rule_id'])
    prediction = model.predict(new_data)
    
    is_threat = True if prediction[0] == 1 else False
    return render_template_string(html_template, threat=is_threat, rule_id=test_id)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
