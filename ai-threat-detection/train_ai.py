import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib


data = pd.read_csv('training_data.csv')
X = data[['rule_id']]  
y = data['is_anomaly'] 


model = RandomForestClassifier(n_estimators=100)


print(" AI is learning from your blockchain logs...")
model.fit(X, y)


joblib.dump(model, 'security_ai_model.pkt')
print(" Step 2 Complete: 'security_ai_model.pkt' (The Brain) is ready!")
