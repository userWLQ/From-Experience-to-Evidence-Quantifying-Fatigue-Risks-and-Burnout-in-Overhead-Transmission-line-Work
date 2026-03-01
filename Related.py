def main():
    # Part 1: Process FatigueInventory.txt to generate Fatigue.txt and fatigue value dictionary
    fatigue_dict = {}  # Create empty dictionary to store eligible user IDs
    with open("risk_Fatigue Inventory.txt", "r", encoding="utf-8") as input_file, \
         open("Fatigue.txt", "w", encoding="utf-8") as output_file:
        for line in input_file:  # Process each line
            # Skip lines containing special characters ("、" or "all")
            if "、" in line or "all" in line:
                continue
            
            line = line.strip()  # Remove leading/trailing whitespace including newline
            if not line:  # Skip empty lines
                continue
                
            data = line.split('\t')  # Split by tab
            if len(data) < 3:  # Ensure at least 3 columns
                continue
            
            try:
                # Check if third column value > 0
                if float(data[2]) > 0:
                    fatigue_dict[data[0]] = 1  # Store user ID in dictionary
                    output_file.write(f"{data[2]} ")  # Write fatigue value (space separated)
            except ValueError:
                # Skip non-numeric values
                continue

    # Part 2: 
    # Process risk_Mental Health Questionnaire.txt to generate pearsonMHQ.txt
    with open("risk_Mental Health Questionnaire.txt", "r", encoding="utf-8") as input_file, \
         open("pearsonMHQ.txt", "w", encoding="utf-8") as output_file:
        for line in input_file:
            print(line, end='')  # Print original line
            
            line = line.replace("\n", "")   # Use strip() consistently
            if not line:
                continue
                
            data = line.split('\t')
            if not data:
                continue
            
            new_line = ""
            for i in range(1, len(data)):
                value = data[i]
                if "、" in value or "all" in value or value.strip() in ("", " "):
                    new_line += "\t0"
                else:
                    new_line += f"\t{value}"
            
            if data[0] in fatigue_dict:
                output_file.write(f"{data[0]}{new_line}\n")

    # Process risk_Occupational Psychology Questionnaire.txt to generate pearsonOPQ.txt
    with open("risk_Occupational Psychology Questionnaire.txt", "r", encoding="utf-8") as input_file, \
         open("pearsonOPQ.txt", "w", encoding="utf-8") as output_file:
        for line in input_file:
            print(line, end='')  # Print original line
            
            line = line.replace("\n", "")   # Use strip() consistently
            if not line:
                continue
                
            data = line.split('\t')
            if not data:
                continue
            
            new_line = ""
            for i in range(1, len(data)):
                value = data[i]
                if "、" in value or "all" in value or value.strip() in ("", " "):
                    new_line += "\t0"
                else:
                    new_line += f"\t{value}"
            
            if data[0] in fatigue_dict:
                output_file.write(f"{data[0]}{new_line}\n")

    # Process FatigueInventory.txt to generate pearsonFI.txt
    with open("risk_Fatigue Inventory.txt", "r", encoding="utf-8") as input_file, \
         open("pearsonFI.txt", "w", encoding="utf-8") as output_file:
        for line in input_file:
            print(line, end='')  # Print original line
            
            line = line.replace("\n", "")   # Use strip() consistently
            if not line:
                continue
                
            data = line.split('\t')
            if not data:
                continue
            
            new_line = ""
            for i in range(1, len(data)):
                value = data[i]
                if "、" in value or "all" in value or value.strip() in ("", " "):
                    new_line += "\t0"
                else:
                    new_line += f"\t{value}"
            
            if data[0] in fatigue_dict:
                output_file.write(f"{data[0]}{new_line}\n")

if __name__ == "__main__":
    main()