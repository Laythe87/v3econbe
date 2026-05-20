#Tutorial: https://www.kaggle.com/code/ramzanzdemir/recommendation-systems-content-based-tf-idf#Creating-the-Cosine-Similarity-Matrix
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import json
import requests
from google import genai



df = pd.read_csv('dataset1.csv').fillna('')
df2 = df.assign(Combined = df['qc'].astype(str) + df['chapters'].astype(str) + df['topics'].astype(str))

tfidf = TfidfVectorizer(stop_words='english')
tfidf_matrix = tfidf.fit_transform(df2['Combined'])
cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
refcode_indices = pd.Series(df2.index, index=df2['refcode'])

client = genai.Client(api_key='')

def recommend(examples):
    global indices
    combined_scores = pd.Series(0, index=df2.index)
    for example in examples:
        example_indice = refcode_indices[example]
        print(example_indice)
        similarity_scores = pd.DataFrame(cosine_sim[example_indice], columns=["score"])
        combined_scores = combined_scores.add(similarity_scores['score'], fill_value=0)
        print(combined_scores)
    combined_scores = combined_scores.sort_values(ascending=False)
    combined_scores = combined_scores[1:11]
    indices = combined_scores.index
    return list(df2['refcode'].iloc[indices])

def genEssayQ(article):
    prompt = f"""
    <article>{article}<article>
    Generate an essay question about this article
    """
    response = client.models.generate_content(model='tunedModels/new-tuning-4dldd6qk9ls1', contents=prompt)
    response = response.text
    return response

def gen_ai(concepts):
    params = {  
        "chatModel": {
        "provider": "gemini",
        "model": "gemini-1.5-flash"
        },
        "embeddingModel": {
            "provider": "gemini",
            "model": "text-embedding-004"
        },
        "optimizationMode": "balanced",
        "focusMode": "webSearch",
        "query": f"""

        <json>
        "Free trade": "14",
        "Trade protection": "14",
        "Comparative advantage": "14",
        "Gov. debt": "11",
        "Income inequality": "12",
        "Wealth inequality": "12",
        "Absolute poverty":"12",
        "Relative poverty":"12",
        "Poverty measurement": "12",
        "Demand-side policies": "13",
        "Supply-side policies": "13",
        "Monetary policy": "13",
        "Fiscal policy" : "13",
        "Trade protection arguments": "15",
        "Trading blocs": "15",
        "Monetary union": "15",
        "World Trade Org.": "15",
        "Floating exchange rates":"16",
        "Fixed exchange rates":"16",
        "Managed exchange rates":"16",
        "Balance of payments": "16",
        "Sustainability":"18",
        "Poverty":"18",
        "Measuring development":"18",
        "Poverty cycles": "19",
        "Economic barriers":"19",
        "Political & social barriers": "19",
        "Demand & Supply": "2",
        "Price mechanism": "2",
        "Market equilibrium": "2",
        "Elasticities": "3",
        "Government intervention":"4",
        "Taxation": "4",
        "Price ceilings":"4",
        "Price floors":"4",
        "Indirect taxes":"4",
        "Subsidies":"4",
    "Common pool resources": "5",
    "Market failure": "5",
        "Negative prod. externalities": "5",
        "Positive prod. externalities": "6",
        "Positive cons. externalities":"6",
        "Negative cons. externalities":"6",
        "Public goods": "6",
        "Merit goods": "6",
        "Market structure":"7",
        "Profit maximisation":"7",
        "Perfect competition":"7",
        "Revenue":"7",
        "Monopoly":"7",
        "Monopolistic comp.":"7",
        "Oligopoly":"7",
        "Collusion":"7",
        "Market power intervention":"7",
        "Economic activity":"8",
        "Standard of living" : "8",
        "National income statistics" : "8",
        "Aggregate demand":"9",
        "Aggregate supply":"9",
        "AD-AS equilibrium":"9",
        "Monetarist AS": "9",
        "Keynesian AS":"9",
        "Long-run AS":"9",
        "Low inflation":"10",
        "Stable inflation":"10",
            "Low unemployment":"10",
            "Unemployment":"10",
        "Inflation/Unemp. tradeoff":"10",
    "Economic growth":"11",
    "Production possibilities curve (PPC)":"11"
        <json>
        
        The json contains concepts covered in IB Economics cirriculum.
        You have access to the internet. Search online for recent economics news from sites like the BBC or the Economist.
        Then, write a 500 word real life example related to {concepts} for an IB Economics Paper 2 Question.
        Only output the article itself, do not include any sources or remarks.
        Write the article like an actual news article. Do not mention anything related to IB Economics, IB students or the context of the question itself.""",
    }

    response = requests.post('http://localhost:3001/api/search', json=params)
    response = response.json()

    return response