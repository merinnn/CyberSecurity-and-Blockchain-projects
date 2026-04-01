import json
def show_ledger():
    print("\n--- IMMUTABLE SECURITY LEDGER ---")
    try:
        with open('ledger.json', 'r') as f:
            for line in f:
                block= json.loads(line)
                print(f"[{block['timestamp']}]")
                print(f"Event: {block['description']}")
                print(f"Hash: {block['current_hash'][:20]}...")
                print("-" * 34)
    except FileNotFoundError:
        print("Error: ledger.json not found. Run your attack first!")
if __name__ =="__main__":
    show_ledger()
