import joblib
import pandas as pd


model = joblib.load('security_ai_model.pkt')

def check_log(new_rule_id):
    
    new_data = pd.DataFrame([[new_rule_id]], columns=['rule_id'])

   
    prediction = model.predict(new_data)

    print(f" Analyzing Log with Rule ID: {new_rule_id}...")

    if prediction[0] == 1:
        print(" ALERT: AI DETECTED A THREAT! (Anomaly found)")
    else:
        print(" Status: Normal behavior. No threat detected.")

if __name__ == "__main__":
    check_log(5501)
    print("-" * 30)
    check_log(5402)
