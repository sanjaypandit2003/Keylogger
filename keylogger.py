import json
import os

FILE_NAME = "logs.json"

# Create file if it does not exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as f:
        json.dump([], f)

def read_logs():
    with open(FILE_NAME, "r") as f:
        return json.load(f)

def write_logs(data):
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)

print("Simple Keyboard Logger")
print("Type something and press Enter")
print("Type 'exit' to stop\n")

while True:
    text = input(">> ")

    if text.lower() == "exit":
        print("Program ended.")
        break

    logs = read_logs()

    for ch in text:
        logs.append({"key": ch})

    logs.append({"key": "ENTER"})

    write_logs(logs)
