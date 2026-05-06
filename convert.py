import pandas as pd
import json

# Loading the excel file
dataframe = pd.read_excel("Scoreboard Test.xlsx")

# Converting to JSON and writing to a file
dataframe.to_json("raw_data.json", orient="records", indent=2)

with open("raw_data.json", "r") as f:
    json_data = json.load(f)
    
# rename PHONE PERFORMANCE key into 'Unnamed 35'
modified_json_data = []

for row in json_data:
    new_row = {}

    for key, value in row.items():
        if key == "PHONE PERFORMANCE":
            new_row["Unnamed: 35"] = value
        else:
            new_row[key] = value

    modified_json_data.append(new_row)



with open("modified_json_data.json", "w") as f:
    json.dump(modified_json_data, f, indent=2)

new_json_data = {}

headers = modified_json_data[0]

for col in range(1, 141):
    key = headers.get(f"Unnamed: {col}")
    
    if key is None:
        continue
    
    new_json_data[key] = {}
    
    for row in modified_json_data[1:]:
        sub_key = row["Unnamed: 0"]
        value = row.get(f"Unnamed: {col}")
        
        new_json_data[key][sub_key] = value

with open("output.json", "w") as f:
    json.dump(new_json_data, f, indent=2)




