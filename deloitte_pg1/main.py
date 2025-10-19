import json
from datetime import datetime


# Convert ISO time to milliseconds
def iso_to_ms(iso):
  dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
  return int(dt.timestamp() * 1000)


# Read JSON file
def read_json(file):
  with open(file) as f:
    return json.load(f)


# Convert data-2.json and combine with data-1.json
def unify_data(data1_file, data2_file):
  data1 = read_json(data1_file)
  data2 = read_json(data2_file)
  # Convert timestamps in data2
  for item in data2:
    item["timestamp"] = iso_to_ms(item["timestamp"])
  return data1 + data2


# Run
if __name__ == "__main__":
  result = unify_data("data-1.json", "data-2.json")
  with open("data-result.json", "w") as f:
    json.dump(result, f, indent=4)
  print("Done! Unified data saved.")
