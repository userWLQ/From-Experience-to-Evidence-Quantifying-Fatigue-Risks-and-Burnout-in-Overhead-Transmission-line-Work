import numpy as np
from scipy.stats import pearsonr

def process_questionnaire(file_path, data_array, label):
    """Process a single questionnaire file and output Pearson correlation results."""
    try:
        with open(file_path, 'r') as file:
            line = file.readline()
            if not line:
                print(f"File {file_path} is empty.")
                return
            # Determine number of columns by splitting the first line by tab
            columns = line.strip().split('\t')
            col_count = len(columns)
    except FileNotFoundError:
        print(f"File {file_path} not found.")
        return

    # Read all lines
    with open(file_path, 'r') as file:
        lines = file.readlines()

    # Initialize data lists for each column
    data = [[] for _ in range(col_count)]

    for line in lines:
        line = line.strip()
        if not line:
            continue
        values = line.split('\t')
        # Skip lines with inconsistent column count (data should be regular)
        if len(values) != col_count:
            print(f"Warning: line '{line}' has mismatched column count, skipping.")
            continue
        for i, val_str in enumerate(values):
            # Convert valid digits to integer, otherwise set to 0
            if val_str.isdigit() and val_str != '':
                data[i].append(int(val_str))
            else:
                data[i].append(0)

    print(f"\n--- {label} ---")
    for i in range(col_count):
        if len(data[i]) == 0:
            continue
        # Ensure both arrays have the same length (use the smaller length)
        min_len = min(len(data_array), len(data[i]))
        if min_len == 0:
            corr = 0.0
            p_val = 1.0
        else:
            corr, p_val = pearsonr(data_array[:min_len], data[i][:min_len])
        corr = round(corr, 4) # type: ignore
        p_val_sci = "{:.4e}".format(p_val)
        # Output question number (starting from 1), correlation coefficient, p-value
        print(f"{i+1}\t{corr}\t{p_val_sci}")

def main():
    # Load core fatigue data
    try:
        fatigue_data = np.loadtxt('./Fatigue.txt')
    except Exception as e:
        print(f"Failed to load Fatigue.txt: {e}")
        return

    # Process the two questionnaires
    process_questionnaire('./pearsonMHQ.txt', fatigue_data, "Mental Health Questionnaire")
    process_questionnaire('./pearsonOPQ.txt', fatigue_data, "Occupational Psychology Questionnaire")

if __name__ == "__main__":
    main()