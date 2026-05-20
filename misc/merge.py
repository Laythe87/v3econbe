import json
import os

def load_questions(filename):
    with open(filename, 'r') as f:
        data = json.load(f)
    return data

"""
def merge_json_files(folder_path):
    merged_data = []
    for filename in os.listdir(folder_path):
        if filename.endswith('.json'):
            file_path = os.path.join(folder_path, filename)
            data = load_questions(file_path)
            merged_data.extend(data)
    return merged_data

# Example usage
folder_path = './outputs'
merged_data = merge_json_files(folder_path)

with open('merged.json', 'w') as f:
    json.dump(merged_data, f, indent=4)

"""
merged = load_questions('merged.json')
concepts2 = load_questions('concepts3.json')
missed = []

for question in merged:
    topics = question['topics']
    numbers = []
    for topic in topics:
        if concepts2[topic] not in numbers:
            numbers.append(concepts2[topic])
    question['chapters'] = numbers

with open('final.json', 'w') as f:
    json.dump(merged, f, indent=4)