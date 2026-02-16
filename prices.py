import csv
import os
import pandas as pd  # ✅ Correct

def combineData():
    bit_path = os.path.join(os.path.dirname(__file__), 'training', 'BTCUSDT_1h.csv')
    eth_path = os.path.join(os.path.dirname(__file__), 'training', 'ETHUSDT_1h.csv')
    sol_path = os.path.join(os.path.dirname(__file__), 'training', 'BTCUSDT_1h.csv')

    bit = []
    eth = []
    sol = []
    
    with open(bit_path, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)  # Skip header
        
        for row in reader:
            bit.append(["bit", row[0], row[1]])  # Process each line
            # row[0] = open_time, row[1] = open, row[2] = high, etc.

    with open(eth_path, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)  # Skip header
        
        for row in reader:
            eth.append(["eth", row[0], row[1]])  # Process each line

    with open(sol_path, 'r') as f:
        reader = csv.reader(f)
        header = next(reader)  # Skip header
        
        for row in reader:
            sol.append(["sol", row[0], row[1]])  # Process each line
            # row[0] = open_time, row[1] = open, row[2] = high, etc.
    
    all_data = bit + eth + sol
    print("All data combined:", all_data)
    # print(bit, eth, sol)

    rows = []
    for data in all_data:
        rows.append({
            'symbol': data[0],
            'time': data[1],
            'price': data[2]
        })
    
    # Create DataFrame
    df = pd.DataFrame(rows)
    
    # Sort by time
    df = df.sort_values('time').reset_index(drop=True)
    
    # Write to CSV
    csv_path = os.path.join(os.path.dirname(__file__), 'training', 'crypto_data.csv')
    df.to_csv(csv_path, index=False)
    
    print(f"Data saved to {csv_path}")

def prices():
    print("Fetching prices...")


if __name__ == "__main__":
    prices()