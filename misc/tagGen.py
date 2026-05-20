import json
from google import genai
from google.genai import types
import uuid

def load_questions(filename):
    with open(filename, 'r') as f:
        data = json.load(f)
    return data

conceptsJson = load_questions('concepts3.json')
concepts = list(conceptsJson.keys())

client = genai.Client(api_key='')


questions = load_questions('api_table_rows.json')

#There are 441 questions in the json file
json1 = questions[0:40]
json2 = questions[40:80]
json3 = questions[80:120]
json4 = questions[120:160]
json5 = questions[160:200]
json6 = questions[200:240]
json7 = questions[240:280]
json8 = questions[280:320]
json9 = questions[320:360]
json10 = questions[360:]

number2 = 0

def hey(dict1):
    prompt = f"""
<json>{dict1}<json>
<list>{concepts}<list>

For each question in the json, generate at most 5 related topics from the predefined list.
Output a json where each item is in the following format:

{{identifier : XXXXXX
topics : [topic1, topic2, ...]}}

Do not explain your thinking process. Only output the json.

"""
    response = client.models.generate_content(model='gemini-2.0-flash-exp', contents=prompt)
    response = response.text
    global number2
    name = number2
    number2 += 1

    with open(f'json{name}.json', 'w') as f:
        json.dump(response, f, indent=4)


hey(json1)
hey(json2)
hey(json3)
hey(json4)
hey(json5)
hey(json6)
hey(json7)
hey(json8)
hey(json9)
hey(json10)








   








