import json 
import csv
def convert_to_csv():
    with open('ledger.json','r') as f_in,open('training_data.csv','w',newline='') as f_out:
        writer = csv.writer(f_out)
        writer.writerow(['rule_id','is_anomaly'])
        for line in f_in:
            block = json.loads(line)
            rule_id = int(block['rule_id'])
            label = 1 if rule_id in [5402,5710,5712] else 0
            writer.writerow([rule_id,label])
    print("Step 1 Complete: 'training_data.csv' has been created!")
if __name__ == "__main__":
    convert_to_csv()
