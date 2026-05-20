from misc.borger import supabase
import json

def load_questions(filename):
    with open(filename, 'r') as f:
        data = json.load(f)
    return data

data1 = load_questions('final.json')

for question in data1:
    identifier = question['identifier']
    topics = question['topics']
    chapters = question['chapters']
    placeholder = (
    supabase.table("api_table")
    .update({"topics": topics, "chapters": chapters})
    .eq("refcode", identifier)
    .execute()
    )
    print(placeholder)
