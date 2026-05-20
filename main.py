from flask import Flask, request, jsonify
from flask_cors import CORS
from misc.borger import supabase
import ai
import json
import uuid



app = Flask(__name__)
CORS(app)

@app.route('/search', methods=['GET'])
def fetch():
    query = request.args.get('query')
    user = request.args.get('user')
    filters = request.args.get('filters')
    print(query)
    print(user)


    filters = filters.split(',')
    chapter = filters[0]
    topic = filters[1]
    command = filters[2]
    print(filters)

    placeholder = (
    supabase.table("history")
    .insert({"user": user, "item": query, "category": 'search'})
    .execute()
    )

    print(placeholder)

    submission = supabase.table("api_table").select()

    if command != "None":
        submission = submission.eq("command", command)
    
    if chapter != "None":
        submission = submission.ilike("chapters", f"%{chapter}%")
 
    if topic != "None":
        submission = submission.ilike("topics", f"%{topic}%")


    response = (submission
    .text_search("qc", query, {
        'type': 'plain',
        'config': 'english'
    })
    .execute()
    )
    response = jsonify(response.json())
    return response

@app.route('/qb', methods=['GET'])
def question():
    refcode = request.args.get('refcode')
    user = request.args.get('user')

    placeholder = (
    supabase.table("history")
    .insert({"user": user, "item": refcode, "category": 'qb'})
    .execute()
    )

    print(placeholder)

    response = (
    supabase.table("api_table")
    .select()
    .text_search("refcode", refcode, {
        'type': 'plain',
        'config': 'english'
    })
    .execute()
    )
    response = jsonify(response.json())
    return response

@app.route('/notes', methods=['GET'])
def note():
    chapters = request.args.get('chapters')
    chapters = chapters.split(',')
    notes = []
    print(chapters)

    if chapters[0] != 'null':
        for chapter in chapters:
            response = (
            supabase.table("note_links")
            .select()
            .eq('chapter', chapter)
            .execute())
            response = response.json()
            response = json.loads(response)
            notes.append(response['data'][0])
    print(notes)
    return jsonify({'data': notes})

@app.route('edit', methods=['GET'])
def edit():
    user = request.args.get('user')
    refcode = request.args.get('refcode')
    


@app.route('/recommend', methods=['GET'])
def recommender():
    user = request.args.get('user')
    print(user)
    response = (
        supabase.table("history")
        .select()
        .eq('user', user)
        .eq('category', 'qb')
        .not_.ilike("item", "SPE%")
        .execute())
    response = response.json()
    response = json.loads(response)
    print(response)
    if response == []:
        history = ['18M.1.HL.TZ1.1a']
    else:
        response = response['data']
        history = list(map(lambda x: x['item'], response))
        print(history)
    
    recommendations = ai.recommend(history)
    response2 = (
        supabase.table("api_table")
        .select()
        .in_('refcode', recommendations)
        .execute()
    )
    response2 = json.loads(response2.json())['data']
    response2 = jsonify(response2)
    return(response2)

@app.route('/history', methods=['GET'])
def history():
    user = request.args.get('user')
    response = (
        supabase.table("history")
        .select()
        .eq('user', user)
        .execute())
    response = json.loads(response.json())['data']
    response = jsonify(response)
    return response

@app.route('/database', methods=['GET'])
def database():
    values = request.args.get('values')
    values = json.loads(values)
    placeholder = (
    supabase.table("api_table")
    .insert({"refcode": "SPE"+str(uuid.uuid4()),"qc": values['question'], "scheme": values['markscheme'], "chapters": values['chapters'], "topics": values['topics'], "command": values['command'], "paper": values['paper'], "level": values['level'], "marks": values['marks']})
    .execute()
    )
    print(placeholder)
    return jsonify('success')

@app.route('/generate', methods=['GET'])
def generate():
    topics = request.args.get('topics')
    topics = topics.split(',')
    print(topics)
    response = ai.gen_ai(topics)
    print(response)
    return response

@app.route('/essayq', methods=['GET'])
def essayQ():
    article = request.args.get('article')
    response = ai.genEssayQ(article)
    return jsonify(response)



if __name__ == '__main__':
    app.run(debug=True)